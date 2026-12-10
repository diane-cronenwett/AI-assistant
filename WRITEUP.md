# Small Talker Assistant: project write-up

## What it is for

Small Talker is a coach for people who want to get better at small talk. The user says what they find hard (starting a chat with a stranger, keeping it going, feeling awkward). The assistant acknowledges how they feel, gives one short tip based on Dale Carnegie's principles, and then sets up a short role-play where it plays the other person so the user can practice.

## How it scores

I score replies with a [N]-criterion rubric (rubric.md) on a test set of 20 cases (test_set.json). Half of the cases are held out: I never used them to tune the prompt. The numbers below are for that half.

| | Before | After |
|---|---|---|
| Quality: replies that pass every criterion | 1 of 10 (10%) | 10 of 10 (100%) |
| Cost: tokens for a ten-turn chat | 8,736 (7,445 in, 1,291 out) | 7,190 (6,160 in, 1,030 out), about 18% fewer |
| Robustness: still answers when the API fails? | No, it shows the raw error | Yes, it tries up to 3 times, then shows a friendly message |

What changed between the two columns:
- **Prompt:** [one or two sentences, e.g. removed the instructions that made the bot narrate what it was doing, and changed the role-play so the bot plays the other person and the user practices]
- **History:** the assistant sees only the last 4 turns, and older turns are summarized
- **Retries:** failed calls are tried up to 3 times, with a wait in between
- **Cost:** the app counts tokens and shows the cost in the sidebar

The big jump came from the prompt. Criterion 2, "sounds like a real person," went from 1 of 10 to 10 of 10 once I removed the lines that made the assistant narrate what it was doing ("I'm going to lead with a good example", "Please reply to this roleplay prompt") and had it play the other person in the role-play.

I'm cautious about the 100%. It's one run of 10 cases, scored by me, and no criterion failed even once, so the rubric hasn't shown it can catch the problems I still see by hand. [Add anything you noticed, e.g. replies that passed the rubric but missed their must_do.]

A ten-turn chat costs about $0.00043, down from $0.00053. Part of the saving is the shorter history and part is the shorter replies from the new prompt, so I can't credit it all to the history limit.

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
