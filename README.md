# Small Talker Assistant

A small-talk coach that helps people get comfortable chatting with strangers, coworkers and new acquaintances. Built for Project 1 of the AI Engineer Bootcamp.

Live app: (https://ai-assistant-nxwaqfxvwzkixsxd6u7zrp.streamlit.app)

## The personality brief

**Who it is:** a friendly small-talk coach who uses Dale Carnegie's principles.
**Its one job:** help someone practice everyday small talk through short, realistic role-plays.
**How it talks:** acknowledges how the user feels, gives one short tip, then plays the other person in a short scene. Ends the scene naturally and gives one quick piece of feedback.

The system prompt in assistant.py is written from this brief.

## How it scores

Start with the one-page write-up: [WRITEUP.md](WRITEUP.md).

| | Before | After |
|---|---|---|
| Quality: pass rate on the held-out half | 1 of 10 | 10 of 10 |
| Cost: tokens for a ten-turn chat | 8,736 | 7,190 |
| Robustness: still answers when the API fails? | No | Yes |

Details are in [results.md](results.md).

## What is in this repository

| Milestone | Files |
|---|---|
| 1. Deploy | streamlit_app.py, the personality brief above |
| 2. Prompt experiments | experiments.md, experiment.py |
| 3. Rubric | rubric.md, collect_replies.py, replies.md, scores.md |
| 4. Test set | assistant.py, test_set.json, run_tests.py, report_scores.py, results/baseline_held_out.json |
| 5. Memory and hardening | the history limit, summaries, retries and cost tracking in assistant.py, results.md, the other files in results/ |
| Write-up | WRITEUP.md |

## What I tested

Everything was tested in English, with text only. Real small talk also depends on tone of voice and body language, which this app can't practice.

## Run it yourself

1. Open this repository in a Codespace.
2. Run `python setup_check.py` and paste your API key when it asks.
3. Run `streamlit run streamlit_app.py`

To run the test set and see the scores:

```
python run_tests.py held_out my_run
python report_scores.py results/my_run_held_out.json
```

The first command saves the replies. Score them by hand with rubric.md before you run the second one.

## Where an AI assistant helped

I used Claude, an AI assistant, to crystallize the system prompt, draft two test cases (21 and 22), and draft this README, the write-up and results.md. I wrote the original prompt, the rubric and the other test cases, scored every reply myself, and chose which changes to keep.
