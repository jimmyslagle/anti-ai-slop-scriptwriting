---
name: scriptwriting
description: Write ad scripts that sound spoken, not written, by adapting proven reference ads into the brand's own voice fingerprint. AI cannot write good scripts cold — references are the default input and the brand script-voice profile is the sound. Every script passes the spoken-script-voice AI-tells check and read-aloud test. Net-new from scratch is the rare fallback. Use whenever the user says write me a script, write a script for this ad, new script ideas, script for this brand, adapt this script, adapt this ad, recreate this script, VSL script, long-form script, 30-second script, 60-second script, story-arc script, problem-solution script, or rewrite this for our brand.
---

# Scriptwriting (Codex)

**Read `skill/scriptwriting/method.md` now, end to end, before you write anything.**
That file is the method — the flow, the output contract, the two gates, and the
hard rules. It is shared with the Claude Code build of this skill, so it says
nothing about how *this* harness spawns a subagent. That one detail is below.
Everything else you need is in the method.

The rest of the skill lives alongside it: `skill/scriptwriting/strategy.md` for
picking the path, and `skill/scriptwriting/processes/` for the ~25 process files
(start at `processes/INDEX.md`). Craft docs are in `creative-strategy-context/`,
routed by `creative-strategy-context/expertise-routing.md`.

## How you spawn the two gates here

The method's step 7 tells you to run both reviewers in their own context. Codex
has no `.claude/agents/`-style registry, so you spawn them by handing over the
definition file yourself. Use your subagent tool — in Codex today that is
`spawn_agent` — twice, in this order:

- **Grounding gate.** Spawn an agent whose instructions are: *"Read
  `skill/reviewers/context-grounding-review.md` in full and follow it exactly."*
  Then give it the user's original task, the draft (write it to a file first so
  the reviewer can lint and read it), the brain root, and the tool pulls you made
  this session. Wait for its verdict.
- **Voice gate.** Once grounding returns `grounded`, spawn a second agent whose
  instructions are: *"Read `skill/reviewers/creative-voice-review.md` in full and
  follow it exactly."* Give it the grounded draft file, the brand voice profile
  if one exists, and the deliverable type. Wait for its verdict.

Each reviewer needs to read files, search, and run `python3` — grant it those.
Their returned verdicts go into the output verbatim. You never write those blocks
yourself, and a reviewer you spawned in your own context is not a reviewer.

## The gates are on you here

Claude Code ships a Stop hook that blocks a script leaving without both receipts.
**Codex does not run project-local hooks, so nothing catches you here.** That
makes the discipline yours: run both gates every single time, before the user
sees anything, and never offer the review as a choice. If you find yourself
typing "want me to run this through the reviewer," you have already failed the
gate — go run it.

If you want the mechanical enforcement in Codex too, see the Codex section of
`README.md`; the hooks in `.claude/hooks/` are plain Python and can be wired into
your own Codex config, at the cost of a one-time approval prompt.
