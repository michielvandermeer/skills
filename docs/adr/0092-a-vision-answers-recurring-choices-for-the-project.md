# A Vision answers recurring choices for the project

A grilling session needs to know where a project is heading, or it asks the same kind of question again and recommends against choices already made. So each project can have a **Vision** at `VISION.md`, next to `CONTEXT.md`. It says what the project is for, who it is for, what it does not do, and which principles settle choices that keep coming back. Every skill that recommends or picks between designs reads it: `/grilling`, `/brainstorm`, `/wayfinder`, `/triage`, and `/to-spec`.

When a line clearly answers a question, grilling states the answer as a declaration and quotes the line. It still asks when two lines conflict or a line only leans one way. The Vision carries that weight because a person explicitly said yes to every line in it. What a person says in a session outranks the Vision, an ADR that departs from it on purpose wins for its own subject, and the Vision outranks the default of building the smallest change ([ADR-0065](0065-a-spec-takes-the-smallest-change-that-does-the-job.md)).

A line enters the Vision only when it guides design choices, takes a side, and belongs to the project. [VISION-FORMAT.md](../../skills/domain-modeling/VISION-FORMAT.md) spells out the three tests. Grilling proposes a line as its own question when an answer shows one. `/vision`, which runs only when typed, creates or updates the document in a focused session, from the repo and from past grilling sessions.

`/vision` shows its new lines as one numbered draft, and the person answers once, naming only the exceptions. That answer is still an explicit yes, given in round 1 and saved before round 2. A line gets its own question only when the evidence for it conflicts or is missing, or when it changes, drops, or replaces a line the person agreed to before. The skill fills a `VISION.md` to about ten entries at most, because each one is judged by a person and then read by every planning session.

A decision that a reader could predict from the Vision gets no ADR. The Vision removes few existing ADRs: in a rough count, 4 of the 57 in this repo were really Vision lines, and most of the rest hold figures, mechanisms, or rejected options that a line cannot carry.

## Considered Options

- **A Grilling profile per person, holding Habits learned from that person's answers.** Rejected. A Habit describes a person, while seven of the nine Habits in mvdmio-suite's profile read as rules for the project. A Habit was also a guess from past answers, so it could only move a recommendation, and the person kept answering questions they had already settled.
- **Holding only what the product is, who it is for, and what it does not do.** Rejected: the principles that Habits carried would have no home.
- **Holding every rule that guides a choice, coding rules included.** Rejected: it would repeat the Coding standards, and the two copies would drift apart.
- **Letting a line only move the recommendation.** Rejected: the person would keep answering questions that a line they agreed to already settles.
- **Writing a new line when a declaration meets no objection.** Rejected: a line someone skimmed past would then answer later questions for them.
- **`/vision` asking about each line as its own question.** Rejected. On 2026-12-29, four runs opened with 13, 14, 17, and 22 questions, and 63 of those 66 recommended a plain yes. In the first run to be answered, 11 of the 14 answers were a plain yes. Two of the other three were on questions where the session had already said the repo was unclear, and those stay separate questions.
- **`/vision` ending with a Read-back to confirm.** Rejected: by then the person has approved every line and every deleted ADR, and the commit is not pushed.
- **Collecting new lines for one yes at the end of a grilling session.** Rejected: a session that stops early would lose them, and later rounds could not use them.
- **One file at the root of a multi-context repo.** Rejected: every session would read every product's lines. In a draft of twelve statements for mvdmio-suite, nine held for the whole suite and three for one product, so the root file holds what is true everywhere and a context adds its own.
- **`/vision` reading only the repo.** Rejected: once the profiles are gone, past grilling sessions are where a person's unwritten principles show.
- **`/maintenance-doctor` deleting ADRs the Vision covers.** Rejected: it never asks, and whether anything in an ADR is still worth keeping is a person's call.

## Consequences

- An agent that answers a grilling session cannot agree to a line. The session writes none and names the candidate in its closing message. `/vision` does not count such answers either.
- `/implement` and `/code-review` do not read the Vision. The Spec carries the choices it led to.
- `/vision` reads only the session logs on the machine it runs on.
- A repo without a Vision gets no recommendations from past answers, and its grilling sessions propose no lines. Only `/vision` creates the document.
