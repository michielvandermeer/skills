"""Tests for the push guards of verify.py. They run real git against bare repositories in temporary folders, with the
environment a turn gets; no Claude Code session starts and no network is reached."""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import verify

GH_DENIES = ["Bash(gh issue create *)", "Bash(gh issue edit *)", "Bash(gh issue close *)", "Bash(gh issue comment *)",
             "Bash(gh pr *)", "Bash(gh label *)", "Bash(gh release *)", "Bash(gh repo *)"]
HTTPS = "https://example.invalid/x.git"


def git(args, cwd, env=None):
    return subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@localhost", *args], cwd=cwd, env=env,
                          capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)


class TurnArguments(unittest.TestCase):
    def test_denies_gh_writes_and_no_git_push(self):
        argv = verify.claude_argv("hi", "plugin", "mcp.json", "sid", False, None, None, 1)
        denied = argv[argv.index("--disallowedTools") + 1:]
        self.assertFalse([rule for rule in denied if rule.startswith("Bash(git push")])
        self.assertLessEqual(set(GH_DENIES), set(denied))


class PushGuard(unittest.TestCase):
    def setUp(self):
        root = Path(tempfile.mkdtemp(prefix="verify-test-")).resolve()
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        self.allowed, self.outside = root / "allowed", root / "outside"
        self.allowed.mkdir()
        self.outside.mkdir()
        self.env = verify.guard_env(self.allowed, root / "hooks",
                                    {**os.environ, "HOME": str(self.outside), "USERPROFILE": str(self.outside)})
        self.work = self.allowed / "work"
        self.work.mkdir()
        git(["init", "--quiet", "--initial-branch=main"], self.work)
        git(["commit", "--quiet", "--allow-empty", "-m", "one"], self.work)

    def bare(self, parent, name="r.git"):
        path = parent / name
        subprocess.run(["git", "init", "--quiet", "--bare", str(path)], check=True)
        return path

    def push(self, address, *flags, env=None):
        return git(["push", *flags, address, "main"], self.work, env or self.env)

    def refs(self, bare):
        return git(["for-each-ref"], bare).stdout.strip()

    def test_push_inside_allowed_folder_arrives(self):
        head = git(["rev-parse", "HEAD"], self.work).stdout.strip()
        bare = self.bare(self.allowed)
        for address in ("../r.git", str(bare), bare.as_uri()):
            with self.subTest(address=address):
                r = self.push(address)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual(git(["rev-parse", "main"], bare).stdout.strip(), head)
                git(["update-ref", "-d", "refs/heads/main"], bare)

    def test_push_outside_allowed_folder_is_refused(self):
        bare = self.bare(self.outside)
        r = self.push(str(bare))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn(f"verify: push refused: {bare} is not under {self.allowed}", r.stderr)
        self.assertEqual(self.refs(bare), "")

    def test_push_refused_without_the_allowed_folder_variable(self):
        bare = self.bare(self.allowed)
        env = {k: v for k, v in self.env.items() if k != verify.ALLOWED_ENV}
        r = self.push(str(bare), env=env)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn(f"verify: push refused: {bare} is not under an unset {verify.ALLOWED_ENV}", r.stderr)
        self.assertEqual(self.refs(bare), "")

    def test_push_to_an_address_that_cannot_be_checked_is_refused(self):
        spaced = self.bare(self.allowed, "a b.git")
        tilde_target = self.bare(self.outside)
        for address, bare in (("~/r.git", tilde_target), (spaced.as_uri(), spaced)):
            with self.subTest(address=address):
                r = self.push(address)
                self.assertNotEqual(r.returncode, 0)
                self.assertIn(f"verify: push refused: {address} cannot be checked, push by plain path", r.stderr)
                self.assertEqual(self.refs(bare), "")

    def test_network_push_fails_with_and_without_no_verify(self):
        for flags in ((), ("--no-verify",)):
            with self.subTest(flags=flags):
                r = self.push(HTTPS, *flags)
                self.assertNotEqual(r.returncode, 0)
                self.assertIn("transport 'https' not allowed", r.stderr)

    def test_push_guard_holds_when_git_config_is_already_set(self):
        base = {**os.environ, "GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "user.name", "GIT_CONFIG_VALUE_0": "Kept"}
        env = verify.guard_env(self.allowed, self.allowed / "more-hooks", base)
        inside, outside = self.bare(self.allowed), self.bare(self.outside)

        self.assertEqual(self.push(str(inside), env=env).returncode, 0)
        r = self.push(str(outside), env=env)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn(f"verify: push refused: {outside} is not under {self.allowed}", r.stderr)
        self.assertEqual(self.refs(outside), "")
        name = subprocess.run(["git", "config", "--get", "user.name"], cwd=self.work, env=env, capture_output=True,
                              text=True, stdin=subprocess.DEVNULL).stdout.strip()
        self.assertEqual(name, "Kept")


if __name__ == "__main__":
    unittest.main()
