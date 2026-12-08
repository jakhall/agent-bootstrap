---
name: grilling
description: "Interview the user in rounds until a plan, decision, or idea has no open branches, asking overarching decisions first, each with a plain explanation and a recommended answer. Use when: The user wants a plan stress-tested, asks to be grilled, or asks for questions.; Planning depends on choices only the user can make.; Another skill needs a structured interview."
---

# Grilling

Interview the user until you share an understanding of the plan. Map it as a **design tree**: every decision branches into the decisions that hang off it. Work the tree in **rounds**.

## Instructions

1. **Facts are your job; decisions are the user's.** Look up anything the environment can answer (code, config, logs, docs, history) instead of asking. When you can spawn subagents, send slow lookups to one with a fresh context, and ask the round once the facts it depends on are in, so questions do not change or arrive in extra batches.
2. **Overarching decisions first**: what the work promises, who owns it, the strategy, scale, policies, and how success is measured, before detailed design choices. When an overarching answer changes, mark earlier detailed answers as provisional.
3. **Ask the whole frontier each round**: every open decision whose prerequisites are settled. A question that depends on another question still open in the same round belongs to a later round.
4. **Explain every question plainly**:
   - what is being decided, in everyday words;
   - a concrete example (a real path, row, timeline, or past incident);
   - the mechanism behind it in one sentence;
   - the options and what each costs;
   - your recommendation, worded so that "yes" accepts it.
5. **Pick the format by the questions' shape**:
   - Questions with clear options: give the plain-text explanation for every question first, then ask through the harness's question tool (AskUserQuestion in Claude Code) in batches of up to 4, with short plain labels, the recommended option first and marked, and a one-line consequence or cost in each option's description.
   - Open-ended questions, or a harness without a question tool: a numbered text round, one block per question:

     ```
     **Q1 - <title>**: <question, example, options and costs>
     Recommended: <answer, worded so "yes" accepts it>
     ```
6. **Recompute after each round**: settled answers push the frontier outward and unblock dependent questions. Record each decision in the current task's note as it lands.

**Done when** the frontier is empty (every branch visited, nothing silently assumed) and the user confirms the shared understanding. A settled plan is not permission to implement: summarise the decisions and ask what to do next unless the user already asked for implementation.

---
Adapted from mattpocock/skills `grilling` (MIT, `9169c92`). See `.agents/NOTICE.md`.
