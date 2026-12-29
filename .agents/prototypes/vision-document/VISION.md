<!-- PROTOTYPE of the VISION.md format. Its lines are examples, not agreed Vision lines. -->

# mvdmio Skills: Vision

A plugin of skills that takes a change from a vague idea to landed code: grill it, write a Spec, implement it.

**For**: developers who let an agent build in their own repos, whatever those repos hold: a website, an Android app, a REST API.

## What it does not do

- **It does not say how a repo's code should be written.** Each repo writes its own Coding standards, and the skills only read them.
- **It does not depend on one host.** A skill works the same on Claude Code and Grok, and what only one host offers stays optional.

## Principles

- **A person decides, then the run finishes alone.** Every choice a person would notice is settled before the build starts, because nobody is there to ask during it.
- **New code always goes through grill, Spec, implement.** A skill may apply edits to documents and settings itself, and files the rest as an Issue.
- **A measured figure beats an argument.** Count or time it before you change it, because reasoning about agents has often turned out wrong.
- **Whoever made it does not judge it.** A fresh agent checks the work, because the author shares its own blind spots.
- **Copy how an existing skill already does it.** Someone who knows one skill can then predict the next.
- **Pin one good setting instead of offering a choice.** An option costs every user a decision, and most would keep the default.
- **A name says what the skill is for.** People find skills by their names, not by reading documentation.
