# Scoring Rubric

Use this in Step 5. Score each surviving idea from 1 to 5 on each criterion, then compute the weighted total out of 100. The helper script `scripts/score_ideas.py` uses these same weights.

## Weights

| Criterion (JSON key) | Weight | What a 5 looks like |
|---|---|---|
| Demo impact (`demo`) | 25 | The first 20 seconds make the problem obvious and the solution feel magical. |
| Feasibility (`feasibility`) | 20 | A working MVP with the core loop is realistic for this team in the time left, with buffer. |
| Theme and judging fit (`fit`) | 15 | Hits the prompt head-on and maps to each stated judging criterion. |
| Gap vs past winners (`gap`) | 15 | Clearly differs from saturated ideas and fills a gap found in the winner analysis, or applies a proven winning pattern to a fresh user. |
| Problem clarity (`problem`) | 10 | A named user with a specific, painful, current problem, statable in one sentence. |
| Technical substance (`tech`) | 10 | Real engineering judges can inspect, without needing a research breakthrough. |
| Sponsor or track fit (`sponsor`) | 5 | Uses the required tool in a way the sponsor would want to show off. If there is no track, score 3. |

Score = sum of (score / 5 x weight). Maximum 100.

## Reading the total

- **80 and above**: strong contender. Recommend it.
- **65 to 79**: viable with a tight scope. Recommend only with a clear MVP cut.
- **Below 65**: pass unless nothing else survives the gates.

## Hard gates (check before scoring)

Drop the idea if it is not finishable, not demoable in under three minutes, not true to the theme, only a thin chat-API wrapper, or indistinguishable from a saturated idea.

## Patterns that tend to win

- A visible transformation on screen.
- A specific user with a specific job.
- A sponsor tool used well, in a way that shows its strength.
- A closed loop: user acts, system responds, result shown immediately.
- A demo that survives bad wifi (seeded data or offline fallback).
- Accessibility or social value when impact is weighted heavily.

## Patterns that tend to lose

- A chatbot with a new name.
- "AI for X" with no defined input or output.
- Platforms shown as mockups instead of working features.
- Projects that need accounts, hardware, or setup judges cannot do quickly.
- Multi-sided marketplaces where only one side can be demoed.
- Anything that depends on a model doing something unreliable on stage with no fallback.

## Quick feasibility check

1. What single core loop must work?
2. Can it run on seeded or mock data if the real integration breaks?
3. Which part is riskiest, and can it be cut or honestly faked?
4. How many real hours does each person have after sleep, meals, and submission work?

If the core loop cannot be finished, lower feasibility by at least two points.
