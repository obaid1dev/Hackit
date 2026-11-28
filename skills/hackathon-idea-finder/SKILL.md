---
name: hackathon-idea-finder
description: Researches real past hackathon winners, analyzes what wins and what is oversaturated, then produces ranked project ideas likely to win a specific hackathon, tailored to its theme, judging criteria, sponsor tracks, time limit, and team skills. Use this whenever someone is entering a hackathon, asks what to build for a hackathon, needs a project idea for a jam, game jam, AI hackathon, build day, or buildathon, wants to know what judges reward or what previous winners built, or says things like "what should I build in 48 hours", "give me a winning idea", "hackathon ideas", "I have a hackathon this weekend", "what won last year", "what's a good project for the sponsor track", or "I'm stuck on what to build". Use it even when the user only mentions a deadline or a theme without saying "idea", because the goal is a project that can be finished and wins.
---

# Hackathon Idea Finder

Produce a short list of project ideas that a small team can finish in the time available, demo in under three minutes, and that judges are likely to reward. Ground every recommendation in evidence from real past winners, not in generic brainstorming.

The loop: **constraints → find real winners → analyze patterns → generate ideas from the gaps → gate → score → present.**

Reference files (read when you reach the step that names them):
- `references/research-playbook.md`: where to search, query templates, what to record. Read before Step 2.
- `references/winner-analysis.md`: how to turn a pile of winners into patterns. Read before Step 3.
- `references/scoring-rubric.md`: weights, gates, win/lose patterns. Read before Step 5.
- `scripts/score_ideas.py`: optional helper that computes weighted scores from a JSON list.

## Honesty rules (apply throughout)

- **Never invent a past winner.** Only cite projects you actually found in search results or fetched pages, and give the URL for each. If you could not find enough, say so and state how many you found.
- **Label evidence.** Mark each claim as "found in research" or "general pattern knowledge." Do not blur the two.
- **Describe winners in your own words.** Do not paste long passages from project pages. Short names and one-line summaries are fine.
- **No web search available?** Say so up front, work from general pattern knowledge (labeled as such), and ask the user to paste the event page, judging criteria, or a few past winners so you can still ground the analysis.
- **Do not promise a win.** Say "likely to be competitive" and be honest about odds and risks.

## Step 1: Gather constraints

Ask only for what is missing and what changes the answer, at most three questions in one message. If the user already gave most of it, state your assumptions in one line and continue.

- **Event**: name, host, and link if there is one. This lets you find past editions.
- **Theme or prompt** and any required tech.
- **Judging criteria** (look on the event page).
- **Sponsor or prize tracks.** Track prizes often have less competition than the overall prize.
- **Time left**, including submission and demo prep. Treat the real build window as about 60% of it.
- **Team**: size and what each person can build. Note if solo.
- **Format**: live demo, recorded video, or written submission only.

## Step 2: Find real past winners

Read `references/research-playbook.md`, then research. The target is **8 to 15 real winning or finalist projects** from:

1. Earlier editions of the same hackathon (best evidence).
2. Similar hackathons with the same theme, sponsor, or audience.
3. Sponsor-track winners, if a track is named.

Run separate searches per source rather than one combined query. Fetch the actual project pages for the strongest finds so your notes come from the project description, not just a search snippet. Record each project in the template from the playbook (name, event, prize, user, problem, stack, demo hook, likely reason it won, URL).

If the event has no history (first edition), use similar events and say that clearly.

## Step 3: Analyze the patterns

Read `references/winner-analysis.md`. From your notes, extract:

- **What wins**: recurring traits in the winners (demo style, problem type, user type, scope).
- **What is saturated**: ideas that appear repeatedly and will be crowded this year.
- **Gaps**: users, problems, or sponsor-tool uses that no winner covered but the theme supports.
- **Judging signal**: what the winners imply judges actually reward, compared with what the criteria say.

Present this as a compact "What the winners tell us" section of 4 to 6 findings, each backed by named examples from your research.

## Step 4: Generate candidates from the gaps

Generate 12 to 20 candidates. Each must have a one-line pitch naming the user, the problem, and the outcome, plus a note on which winner pattern it borrows from and how it differs from past winners.

Use at least three idea sources: pain points from the theme, high-impact demo moments, sponsor-tool capabilities, and remixes (a proven winning pattern applied to a fresh user or domain).

**Hard gates.** Drop any candidate that is not:
- Finishable by this team in the build window.
- Demoable in under three minutes with a clear before and after.
- True to the actual theme.
- More than a thin wrapper over one chat API.
- Clearly different from the saturated ideas you identified.

## Step 5: Score

Read `references/scoring-rubric.md`. Score the survivors 1 to 5 on each criterion. To compute totals reliably, write the scores to a JSON file and run `python scripts/score_ideas.py ideas.json` if code execution is available; otherwise compute by hand using the weights. Show a compact table for the top candidates only.

## Step 6: Present the winners

Start with the "What the winners tell us" findings, then the top 3 ideas (or 1 if asked). For each idea:

- **Name and one-line pitch**
- **User and problem** in two sentences
- **Evidence**: which past winners or patterns support it, and how it is different (with the source URLs)
- **Demo moment**: the single scene that wins the room
- **MVP cut**: what to build first and what to leave out
- **Suggested stack**, matched to the team
- **Track fit** and how it uses the sponsor tool
- **Biggest risk and the fallback**
- **Judging-criteria map**: one line per stated criterion

Then recommend one pick in two sentences. List the sources you used at the end.

## Step 7: Offer one next step

Offer exactly one: a detailed build prompt for the chosen idea, a three-minute demo script and pitch outline, or a task split for the team.

## Principles

- **Evidence first.** An idea with a named pattern from real winners beats a clever idea with no support.
- **Scope is the main failure mode.** When in doubt, cut a feature.
- **The demo is the product.** Design around one scene that works reliably.
- **Specific beats broad.** A named user with a named job outperforms "AI for everyone."
- **Judging criteria are the spec.** Map every idea to them.
