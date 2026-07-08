# Anti-AI-Slop Script Writing Skill

A drop-in Claude Code skill for writing ad scripts that sound **spoken, not written** — and a small library of the craft docs that make it work. It's built to beat the thing every AI script does by default: clean, smooth, em-dash-cadenced copy that reads fine on the page and dies the second someone says it out loud.

This is a standalone slice of the [Parker](https://github.com/) marketing-intelligence brain, extracted so anyone can copy it into their own setup and use it.

## What it actually does

The skill enforces one belief: **AI cannot write a good script cold.** Left to invent from scratch, it produces plausible, tell-ridden ad copy. So the default flow is **reference-driven adaptation** — find a proven ad, keep its structural skeleton, and rewrite every word in the brand's own voice. Net-new from scratch is the rare fallback, and even then it's held to the same voice doctrine.

Every draft passes two gates before it ships:

- **The spoken-script-voice AI-tells audit** — no em-dash cadence, no smooth triplets, no "it's not just X, it's Y," no signposted transitions, no over-clean grammar, no abstractions where a real, named thing belongs. The mess stays in: the placed "so," "honestly," "I mean," the false start, the repeated word — voiced where a real person's thought actually turns.
- **The read-aloud test** — if it sounds like an ad, it has a tell. Cut it to plain speech.

That doctrine lives in [`creative-strategy-context/spoken-script-voice.md`](creative-strategy-context/spoken-script-voice.md) — it's the heart of the whole thing.

## What's in here

```
.claude/
  skills/scriptwriting/        The skill: SKILL.md, strategy.md, and ~25 process files
                               (adapt-a-reference, script-from-review, write-vsl, and more)
  hooks/craft-context.py       A UserPromptSubmit hook that injects the doc catalog every turn
  settings.json                Wires the hook in — so the craft docs load themselves

creative-strategy-context/     The knowledge docs the skill reads:
  spoken-script-voice.md         ← the anti-AI-slop core: human-voice doctrine + AI-tells audit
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

Copy this repo's `.claude/`, `creative-strategy-context/`, and `system/` folders into the root of any project you run Claude Code in (a brand workspace, a repo, wherever your ad work lives). Then just ask:

> *write me a script for a 30-second cold-traffic ad*

The skill triggers on natural phrases — "write me a script," "adapt this ad," "VSL script," "rewrite this for our brand," and more. On every turn, the bundled hook drops the craft catalog in front of the model so it loads the right docs instead of writing from memory.

## The Parker MCP dependency

The skill is designed to run on real evidence, not vibes — proven reference ads, actual customer language from reviews and comments, the account's current format performance. It pulls all of that through the **Parker MCP**, which connects a brand's ad account, organic socials, reviews, surveys, and the competitor ad library. [`system/parker-tools.md`](system/parker-tools.md) is the full inventory of what it can reach.

**You can still use the skill without Parker MCP** — hand it a reference ad and some real customer quotes yourself, and the voice doctrine and adaptation method do the rest. But the more real data it can reach, the less it runs on guesses. If a data path isn't connected, the skill is built to say so plainly rather than invent numbers.

## A couple of honest notes

- **The skill routes to sibling skills that aren't in this bundle** — hooks, headlines, iterations, AI-ad-generation. Those references degrade gracefully; the hook *doctrine* (`hooks.md`, `hook-psychology.md`) is included, so scripts still get their openers right. This repo is the scriptwriting slice on purpose.
- **Scriptwriting is actively being trained.** Treat the output as a strong starting point a human should read out loud and refine, not a finished product. Adapt the docs to your brand rather than assuming they're locked.
- Some skill files reference a brand's own vault docs (a `sub-context-docs/visual-vocabulary.md`, a brand voice profile). Those are files you build up over time for your brand; when they don't exist yet, the skill works without them.

## License

See [LICENSE.md](LICENSE.md).
