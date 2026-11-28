# Hackathon Idea Finder

A Claude skill that helps you pick a hackathon project that can actually win.

Instead of brainstorming from scratch, it researches **real past winners**, analyzes **what wins and what is oversaturated**, finds **gaps**, and then proposes ranked ideas that fit your theme, judging criteria, sponsor tracks, time limit, and team.

## What it does

1. **Gathers your constraints**: event, theme, judging criteria, sponsor tracks, hours left, team skills, demo format.
2. **Finds real past winners** from earlier editions, similar events, and sponsor tracks (Devpost, official sites, GitHub, write-ups), with a source link for every project.
3. **Analyzes the patterns**: what winners have in common, which ideas are crowded, where the gaps are, and what judges seem to reward.
4. **Generates 12 to 20 candidates** from those gaps, then drops any that are not finishable, demoable in three minutes, on-theme, or distinct.
5. **Scores the survivors** on a weighted rubric (demo impact, feasibility, judging fit, gap vs past winners, problem clarity, technical substance, sponsor fit).
6. **Gives you the top 3** with the demo moment, MVP cut, stack, risks, fallback, and a judging-criteria map, plus one recommended pick.

It never invents past winners. Every cited project comes with a URL, and the skill labels what it found in research versus what is general knowledge.

## Install

### Claude.ai (web or desktop)

1. Download `hackathon-idea-finder.skill` from the [Releases](../../releases) page, or zip the `skills/hackathon-idea-finder` folder yourself.
2. In Claude, open **Settings > Capabilities > Skills** and upload the file.
3. Turn on web search so the skill can research past winners.

### Claude Code

Copy the skill folder into your skills directory:

```bash
git clone https://github.com/obaid1dev/hackathon-idea-finder.git
mkdir -p ~/.claude/skills
cp -r hackathon-idea-finder/skills/hackathon-idea-finder ~/.claude/skills/
```

For a single project, use `.claude/skills/` inside that project instead.

## Use it

Just describe your hackathon. Examples:

- "I have a 36-hour AI hackathon this weekend, two devs, one designer. What should we build?"
- "What did the winners of HackMIT build last year, and what should I build for it?"
- "We're going for the Stripe track at ETHGlobal. Find us an idea that can win."
- "I'm solo, 24 hours, theme is climate. Give me three ideas and one pick."

More prompts are in [`examples/example-prompts.md`](examples/example-prompts.md).

The more you share (event name, judging criteria, sponsor tracks, hours, team skills), the better the research and the ideas.

## Repo layout

```
skills/hackathon-idea-finder/
  SKILL.md                      the skill: workflow and honesty rules
  references/
    research-playbook.md        where to find real winners and what to record
    winner-analysis.md          turning winners into patterns, gaps, findings
    scoring-rubric.md           weights, gates, win and lose patterns
  scripts/
    score_ideas.py              optional weighted scoring helper
examples/
  example-prompts.md
```

## Scoring helper

If your Claude has code execution, the skill can compute scores with:

```bash
python skills/hackathon-idea-finder/scripts/score_ideas.py ideas.json
```

`ideas.json` is a list like:

```json
[{"name": "Idea A", "demo": 5, "feasibility": 4, "fit": 4, "gap": 4, "problem": 4, "tech": 3, "sponsor": 3}]
```

Scores run from 1 to 5. Totals above 80 are strong, 65 to 79 are viable with a tight scope, and below 65 are a pass.

## Limits

- It needs web search to research real winners. Without it, the skill says so and works from general patterns, or asks you to paste the event page and a few past winners.
- Results depend on what is publicly findable. For a brand-new event with no history, it uses similar events and lowers its confidence.
- No tool can guarantee a win. The goal is to give you a finishable idea with the best evidence-based odds.

## Contributing

Ideas for improvement are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
