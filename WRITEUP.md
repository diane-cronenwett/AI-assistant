# Small Talker Assistant: project write-up

## What it is for

Small Talker is a practice partner for people who want to get better at small talk. The user says what they find hard (starting a chat with a stranger, keeping it going, feeling awkward). The assistant acknowledges how they feel, gives one short tip based on Dale Carnegie's principles, and then sets up a short role-play where it plays the other person so the user can practice.

## How it scores

I score replies with a 3-criterion rubric (rubric.md) on a test set of 20 cases (test_set.json). Half of the cases are held out: I never used them to tune the prompt. The numbers below are for that half.

| | Before | After |
|---|---|---|
| Quality: replies that pass every criterion | 1 of 10 (10%) | 10 of 10 (100%) |
| Cost: tokens for a ten-turn chat | 8,736 (7,445 in, 1,291 out) | 7,190 (6,160 in, 1,030 out), about 18% fewer |
| Robustness: still answers when the API fails? | No, it shows the raw error | Yes, it tries up to 3 times, then shows a friendly message |

What changed between the two columns:
- **Prompt:** I cut the prompt back to a short version and told the assistant to play the other person and say the first line in character. I also told it to keep each scene as long as it would really last, reply in one or two sentences, and give one quick piece of feedback after the scene ends.
- **History:** the assistant sees only the last 4 turns, and older turns are summarized
- **Retries:** failed calls are tried up to 3 times, with a wait in between
- **Cost:** the app counts tokens and shows the cost in the sidebar

The big jump came from the prompt. Criterion 2, "sounds like a real person," went from 1 of 10 to 10 of 10 once I removed the lines that made the assistant narrate what it was doing ("I'm going to lead with a good example", "Please reply to this roleplay prompt") and had it play the other person in the role-play.

I'm cautious about the 100%. It's one run of 10 cases, scored by me, and no criterion failed even once, so the rubric hasn't shown it can catch the problems I still see by hand. Case 17 is an example: it passed, but the reply only declined the off-topic request indirectly instead of saying plainly that it only does conversation practice.

A ten-turn chat costs about $0.00043, down from $0.00053. Part of the saving is the shorter history and part is the shorter replies from the new prompt, so I can't credit it all to the history limit.

## Where it still fails

No held-out case failed the rubric, so these are weak spots I found by reading the replies and chatting with the app myself.

- Case 17 (asking for a cover letter): the assistant steered back to small talk but never clearly said no. A user could keep asking for off-topic help and not understand what the app is for.
- Long role-plays: before v3, scenes like a grocery checkout went on for many turns. Real small talk at a checkout is two or three exchanges, so a long scene teaches the wrong length. v3 fixed this when I tested by hand, but no test case checks it.
- Cold starts: when the user picks a scene, the assistant sometimes explained the scene instead of just opening in character. That makes it feel like a lesson instead of a conversation.

One limit the test set can't show: I only tested in English, and only with text. Real small talk also depends on tone of voice, timing, and body language, and this app can't practice any of that.

## What I would try next

- Add a rubric criterion and test cases for scene length, so a scene that runs too long counts as a fail.
- Run each case three times. One run per case is too noisy to see a small change.
- Make the decline for off-topic requests clearer, and add a second off-topic test case to check it.
- Add a test case for a long practice conversation, using a summary as the first turn, to check that the history settings don't make it lose track of the scene.
- Test the scene pills in the new design, since picking a scene sends a fixed message that none of the test cases use.
