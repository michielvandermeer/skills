# A grilling session reads code itself or sends an Explorer, and waits for a report its Round leans on

A `/grilling` session finds its own facts. For each fact from the code, the Driving session chooses: it reads a file itself when it can name the file, and it sends an **Explorer** when the read spans many files. That read costs less on the Explorer's smaller model, and it stays out of a context that has to last the whole session. `/brainstorm` and `/explain` choose the same way. One rule is fixed. A Round that leans on a running Explorer's report is not posted before the report lands, however long that takes, because a Round built on a guess is rebuilt. Round 1 may go out while Explorers run only when it asks scope alone, which needs no facts from the code.

The session used to read no code at all. A count of 55 grilling sessions from 2026-10-15 to 2026-12-09 showed that rule was neither kept nor needed. The Driving session opened code itself in 31 of the 55. In 29 sessions it opened a file an Explorer had already read, 74 times in all. The wide reads already went to Explorers without the rule's help: 66 of the 106 dispatches opened sixteen or more files, and Explorers took a median of 72% of a session's tokens. Anthropic's guidance for current models gives the same direction ("Unhobbling agent harnesses", 2026-12-08): "Tell Claude when sub-agent delegation is worthwhile." and "Avoid mandatory delegation."

## Considered Options

- **The session reads no code, and every fact from the code arrives as an Explorer's report.** Rejected. This ADR held that rule until December 2026, on the argument that every file the session reads stays in its context for the whole session. The count above showed sessions broke it in more than half the cases, and where they kept it they waited a median of 264 seconds for a sub-agent to read a file the brief already named.
- **A fixed line: read what you can name, dispatch what you must search for.** Rejected. It is still a required dispatch, with the line drawn in advance. A search that one command answers is cheaper in the session.
- **Keep the old rule and have Explorers quote the lines they cite**, so the session has no reason to open the file again. Rejected. It keeps a rule that 31 of 55 sessions broke, and it makes every report longer.
- **A time limit on waiting for an Explorer.** Rejected. A Round built on guesses costs more than the wait.

## Consequences

- Nothing stops a session from walking many files itself. A later count of the session logs, `benchmark/recount_grilling.py`, shows whether sessions began to. The figures to compare with: Explorers took 72% of a session's tokens, 5 of 55 sessions posted a Round while an Explorer ran, and the main session opened code in 31 of 55.
- A fact only the user holds is a question, with a line saying why it could not be found.
- A report that lands after a Round is posted waits for the next Round.
