# Results

All scores use rubric.md. A reply passes when it passes every criterion. One run per case.

## Held-out half (10 cases, never used for tuning)

| Run | Prompt | Pass rate | C1 example | C2 real person | C3 feedback |
|---|---|---|---|---|---|
| baseline_held_out | original | 1 of 10 (10%) | 9/10 | 1/10 | 6/10 |
| final_held_out | v3 | 10 of 10 (100%) | 10/10 | 10/10 | 10/10 |

Note: the run_tests.py starter check flags case 3 because its input is "ok", the same as a starter example. Case 3 is my own case, so I ran it anyway.

## Tuning half (12 cases)

| Run | Prompt | Pass rate |
|---|---|---|
| tuned_v3 | v3 | 12 of 12 (100%) |

Added two tuning cases during tuning (21: freezing up when a cashier asks "how's it going", 22: reversed role-play roles).

## Cost: one ten-turn chat (same 10 messages both times)

| Settings | Tokens in | Tokens out | Total | Cost |
|---|---|---|---|---|
| Before: original prompt, history 100, no summary | 7,445 | 1,291 | 8,736 | $0.00053 |
| After: v3 prompt, history 4, summarize on | 6,160 | 1,030 | 7,190 | $0.00043 |

Prices: $0.0433 per million input tokens, $0.159 per million output tokens (gemma-4-26b-a4b-it on OpenRouter).

## Robustness

| | Before | After |
|---|---|---|
| API fails | The visitor sees the raw error | Up to 3 tries with a wait in between, then a friendly "try again in a minute" message |

## Limits
- One run per case. Replies vary from run to run.
- I scored every reply myself.
- No criterion failed in the final run, so the rubric hasn't shown it can catch every problem.
