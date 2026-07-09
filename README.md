# Anti-AI-Slop Script Writing Skill

A drop-in Claude Code skill for writing ad scripts that sound **spoken, not written** — and the craft docs and independent review agents that make it work. It's built to beat the thing every AI script does by default: clean, smooth, em-dash-cadenced copy that reads fine on the page and dies the second someone says it out loud.

This is a standalone slice of the Parker marketing-intelligence brain, extracted so anyone can copy it into their own setup and use it.

## What it actually does

The skill enforces one belief: **AI cannot write a good script cold.** Left to invent from scratch, it produces plausible, tell-ridden ad copy. So the default flow is **reference-driven adaptation** — find a proven ad, keep its structural skeleton, and rewrite every word in the brand's own voice. Net-new from scratch is the rare fallback, and even then it's held to the same voice doctrine.

The AI-tells doctrine — no em-dash cadence, no smooth triplets, no "it's not just X, it's Y," no rhetorical self-questions, no throat-clearing openers, no abstractions where a real named thing belongs, and the mess *kept in* (the placed "so," "honestly," the false start, the repeated word) — lives in [`creative-strategy-context/spoken-script-voice.md`](creative-strategy-context/spoken-script-voice.md) and [`creative-strategy-context/ai-writing-tells.md`](creative-strategy-context/ai-writing-tells.md). Those two docs are the heart of the whole thing.

## The review gates — why this isn't just a prompt

The important part: **the skill doesn't grade its own paper.** Before any script reaches you, it automatically spawns two *independent* reviewer agents — running in their own context, having not written the draft — and both have to pass. This is the difference between a skill that *says* "avoid AI tells" and one that actually catches them.

- **Grounding gate** (`.claude/agents/context-grounding-review.md`) — an independent strategist that re-reads the method docs, runs `scripts/grounding-check.py`, and verifies the script was built from real context: no fabricated facts, numbers and specs trace to a source, the methods were applied not just cited. Returns `grounded` or `bounced`.
- **Voice gate** (`.claude/agents/creative-voice-review.md`) — an independent reader that runs the mechanical linter `scripts/voice-lint.py` against the AI-tells doctrine, then judges every flag by ear (catching what regex can't) and rewrites in the brand's register. Returns `ships` or `flagged`.

Both run every time, on their own, before you see anything — never offered as a "want me to review it?" The script comes back with both verdicts attached. If either bounces, the skill regenerates and re-runs rather than annotating around it.

And it's not on the honor system: a bundled **Stop hook** (`.claude/hooks/gate-check.py`) checks every finished turn. If a script-shaped deliverable is going out without its two review verdicts, the hook blocks the turn and sends the model back to run the gates. The skill instructs; the hook enforces.

The linters are plain Python (standard library only — nothing to install). You can run them yourself: `python3 scripts/voice-lint.py yourscript.md`.

## What's in here

```
.claude/
  skills/scriptwriting/        The skill: SKILL.md, strategy.md, and ~25 process files
                               (adapt-a-reference, script-from-review, write-vsl, and more)
  agents/
    context-grounding-review.md    the grounding gate — built from the right context, nothing faked
    creative-voice-review.md       the voice gate — the independent AI-slop reviewer
  hooks/
    craft-context.py           injects the doc catalog every turn, so the craft docs load themselves
    pull-log.py                logs MCP data pulls so the grounding gate can verify them
    gate-check.py              blocks any script from shipping without both review verdicts
  settings.json                wires all three hooks in

scripts/
  voice-lint.py                mechanical AI-tells linter (the voice gate runs this)
  grounding-check.py           deterministic grounding checker (the grounding gate runs this)

creative-strategy-context/     The knowledge docs the skill and the gates read:
  spoken-script-voice.md         ← the anti-AI-slop core: human-voice doctrine + AI-tells audit
  ai-writing-tells.md            ← the written-slop sign families the voice gate lints against
  scriptwriting.md               the scriptwriting craft, cold-audience principles
  adapting-scripts.md            the 1:1 reference-adaptation method (the default flow)
  visual-vocabulary-method.md    per-beat visual direction, in-play/adjacent/out-of-play
  hooks.md                       the hook format taxonomy with examples
  hook-psychology.md             the why-layer beneath hooks
  emotional-delivery-and-timing.md   the emotional landing state + buying-phase model
  customer-review-mining-method.md   pulling real customer language for the script
  organic-social-analysis.md     reading organic feeds as a strategist
  creative-strategy-fundamentals.md  the senior-strategist priors behind the idea gate
  expertise-routing.md           the router — which docs to load for a given script task

system/parker-tools.md         What the Parker MCP can pull (reference ads, reviews, etc.)
```

## Installing it

Copy this repo's `.claude/`, `creative-strategy-context/`, `scripts/`, and `system/` folders into the root of any project you run Claude Code in (a brand workspace, a repo, wherever your ad work lives). Then just ask:

> *write me a script for a 30-second cold-traffic ad*

The skill triggers on natural phrases — "write me a script," "adapt this ad," "VSL script," "rewrite this for our brand," and more. On every turn, the bundled hook drops the craft catalog in front of the model so it loads the right docs instead of writing from memory, and the two review agents run automatically before the script comes back.

Keep the folder layout intact — the skill spawns the agents by their `.claude/agents/` path and the agents run the linters by their `scripts/` path, so those relative locations matter.

## The Parker MCP dependency

The skill is designed to run on real evidence, not vibes — proven reference ads, actual customer language from reviews and comments, the account's current format performance. It pulls all of that through the **Parker MCP**, which connects a brand's ad account, organic socials, reviews, surveys, and the competitor ad library. [`system/parker-tools.md`](system/parker-tools.md) is the full inventory of what it can reach.

**You can still use the skill without Parker MCP** — hand it a reference ad and some real customer quotes yourself, and the voice doctrine, the adaptation method, and both review gates all still run. But the more real data it can reach, the less it runs on guesses. If a data path isn't connected, the skill is built to say so plainly rather than invent numbers.

## A couple of honest notes

- **The skill routes to sibling skills that aren't in this bundle** — hooks, headlines, iterations, AI-ad-generation, and a `self-improvement-intake` that logs a one-line trace when the grounding gate bounces. Those references degrade gracefully; the review gates and the hook *doctrine* (`hooks.md`, `hook-psychology.md`) are all here, so scripts still ship reviewed and get their openers right. This repo is the scriptwriting slice on purpose.
- **Scriptwriting is actively being trained.** Treat the output as a strong starting point a human should read out loud and refine, not a finished product. Adapt the docs to your brand rather than assuming they're locked.
- Some skill files reference a brand's own vault docs (a `sub-context-docs/visual-vocabulary.md`, a brand voice profile, a `strategy/` folder). Those are files you build up over time for your brand; when they don't exist yet, the skill works without them.

## License

See [LICENSE.md](LICENSE.md). PolyForm Noncommercial 1.0.0 — free to use and adapt for noncommercial purposes.
