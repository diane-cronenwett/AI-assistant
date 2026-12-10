# Small Talker Assistant: project write-up

## What it is for

Small Talker is a coach for people who want to get better at small talk. The user says what they find hard (starting a chat with a stranger, keeping it going, feeling awkward). The assistant acknowledges how they feel, gives one short tip based on Dale Carnegie's principles, and then sets up a short role-play where it plays the other person so the user can practice.

## How it scores

I score replies with a [N]-criterion rubric (rubric.md) on a test set of 20 cases (test_set.json). Half of the cases are held out: I never used them to tune the prompt. The numbers below are for that half.

| | Before | After |
|---|---|---|
| Quality: replies that pass every criterion | 1 of 10 (10%) | [X] of 10 ([X]0%) |
| Cost: tokens for a ten-turn chat | [tokens] | [tokens] |
| Robustness: still answers when the API fails? | No, it shows the raw error | Yes, it tries up to 3 times, then shows a friendly message |

What changed between the two columns:
- **Prompt:** [one or two sentences, e.g. removed the instructions that made the bot narrate what it was doing, and changed the role-play so the bot plays the other person and the user practices]
- **History:** the assistant sees only the last [N] turns, and older turns are summarized
- **Retries:** failed calls are tried up to 3 times, with a wait in between
- **Cost:** the app counts tokens and shows the cost in the sidebar

[One honest paragraph on the quality number. If the change is big, name what caused it (e.g. Criterion 2, "sounds like a real person," went from 1/10 to X/10). If it's small, say so: with 10 cases, one reply is 10 points.]

A ten-turn chat costs about $[amount].

## Where it still fails

[List 2 to 4 failing held-out cases. For each: the case number, what went wrong, and why it matters for someone practicing small talk.]

- [Case __: ...]
- [Case __: ...]

One limit the test set can't show: [e.g. I only tested English, and only with text. Real small talk includes tone and body language.]

## What I would try next

- [The fix for your most common remaining failure]
- Run each case three times. One run per case is too noisy to see a small change.
- [Shorten the system prompt, if it's a big part of the input tokens]
- [Add a test case for a long practice conversation, using a summary as the first turn]
- [Something else you noticed]

