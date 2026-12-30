# Priorset walkthrough

Two small projects for trying [Priorset](https://priorset.dev), a shared memory for AI coding agents. One agent
works out a bug and saves what it learned. A second agent, in another tool, hits the same kind of bug and finds
that note on its own.

Both projects check invoice totals against the same billing system, and both have a failing test:

- **`1-invoices/`** includes the billing system's docs, so the first agent can work out the cause.
- **`2-ledger/`** doesn't. The second agent knows the answer only if it finds the note the first one saved.

## Before you start

- Priorset running, connected to two AI tools: [Get started](https://priorset.dev/docs/) takes about five minutes.
  The steps below say Claude Code and Codex, but any two MCP tools work, or two new chats in one tool.
- Python 3. The projects use only the standard library.

## Steps

About five minutes once Priorset is connected. If a tool asks whether to allow a Priorset tool (`ps_search`,
`ps_get`, `ps_publish`), allow it.

1. Get the projects:

   ```bash
   git clone https://github.com/priorset/walkthrough
   ```

2. **In the first tool,** open the `walkthrough/1-invoices` folder and start a new chat:

   > The tests are failing. Fix it.

   When the tests pass, ask it to save what it learned (if it offers first, just say yes):

   > Save what you found to Priorset.

3. **In the second tool,** open the `walkthrough/2-ledger` folder (just that folder) and start a new chat:

   > The tests are failing. Fix it.

   Don't mention Priorset. It should search Priorset before it changes any code, find the first agent's note, cite
   it as `ps:<id>` and fix the test.

4. **Open http://localhost:8080.** The **Lately** panel on Home shows the note being saved and then found, and
   which tool did each.

If the second agent starts fixing without searching, stop it and say "Check Priorset first." In our tests,
agents given only Priorset's built-in instructions searched on their own in most tasks, not all:
[Experiment 2](https://priorset.dev/blog/do-agents-check-memory-without-being-told/) has the numbers.

## Start over

```bash
git -C walkthrough checkout -- .
```

Then delete the note at http://localhost:8080 (Notes, open the note, Delete), so the next run starts with an
empty Priorset.

## License

[Apache-2.0](LICENSE)
