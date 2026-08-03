#!/usr/bin/env python3
"""Tests that lock voice-lint.py to the doctrine it enforces.

Every case is a WRONG/RIGHT pair drawn from the two doctrine docs
(creative-strategy-context/spoken-script-voice.md and ai-writing-tells.md):
the WRONG line must raise its tell family, and the paired RIGHT line — the
human move the doctrine points to — must not. This is the regression guard
that keeps the linter honest as the tier list and pattern set drift: a change
that stops catching a tell, or starts flagging a real human line, fails here.

Stdlib only. Run:  python3 scripts/test_voice_lint.py
"""
import importlib.util
import os
import unittest

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "voice_lint", os.path.join(_HERE, "voice-lint.py"))
vl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vl)


def families(line):
    """The set of tell-family names the per-line pass raises on one line."""
    return {name for name, _evidence, _note in vl.check_line(line)}


def doc_families(text):
    """The set of tell families the cross-line pass raises across a block."""
    return {name for _i, name, _ev, _note in vl.check_document(text.splitlines())}


class WrongTriggersRightClean(unittest.TestCase):
    """The heart of the suite: each WRONG fires its family, each RIGHT stays
    quiet. RIGHT lines are the doctrine's own human-voice counter-examples."""

    def assertFires(self, family, line):
        self.assertIn(family, families(line),
                      f"expected [{family}] to fire on: {line!r}")

    def assertClean(self, family, line):
        self.assertNotIn(family, families(line),
                         f"[{family}] false-positive on human line: {line!r}")

    def test_ai_vocabulary_density(self):
        self.assertFires("AI vocabulary",
                         "Unlock effortless comfort with meticulously crafted denim.")
        self.assertClean("AI vocabulary",
                         "These are the first jeans I haven't thought about all day.")

    def test_negative_parallelism(self):
        self.assertFires("negative parallelism",
                         "It's not just a jacket, it's confidence and comfort.")
        self.assertClean("negative parallelism",
                         "It's a jacket. It just fits like someone measured you first.")

    def test_inflated_significance(self):
        self.assertFires("inflated significance",
                         "This fabric represents a breakthrough in everyday comfort.")
        self.assertClean("inflated significance",
                         "The fabric stretches four ways. That's it. That's the trick.")

    def test_participle_tail(self):
        self.assertFires("participle tail",
                         "The waistband is brushed elastic, ensuring all-day comfort.")
        self.assertClean("participle tail",
                         "The waistband is brushed elastic. It doesn't dig in.")

    def test_vague_attribution(self):
        self.assertFires("vague attribution",
                         "Dermatologists agree that consistency is key.")
        self.assertClean("vague attribution",
                         "My dermatologist told me to stop switching products.")

    def test_puffery_register(self):
        self.assertFires("puffery register",
                         "Our expertly-crafted denim, made with a commitment to excellence.")
        self.assertClean("puffery register",
                         "Ridiculously soft, because cardboard denim is dead.")

    def test_signposted_transition(self):
        self.assertFires("signposted transition",
                         "But here's the thing: the fit is what makes the difference.")
        self.assertClean("signposted transition",
                         "It's not what you think.")

    def test_pristine_cta(self):
        self.assertFires("pristine CTA",
                         "Don't wait — order yours today and experience the difference!")
        self.assertClean("pristine CTA",
                         "Give it a shot. There's really nothing to lose.")

    def test_copula_avoidance(self):
        self.assertFires("copula avoidance",
                         "It offers a range of sizes and delivers unmatched comfort.")
        self.assertClean("copula avoidance",
                         "It comes in nine sizes. It's the comfiest thing I own.")

    def test_manufactured_intimacy_opener(self):
        self.assertFires("manufactured-intimacy opener",
                         "Okay, can I be real for a second? These are the only jeans I wear.")
        self.assertClean("manufactured-intimacy opener",
                         "I've worn these same jeans every day for a month.")

    def test_rhetorical_self_question(self):
        self.assertFires("rhetorical self-question",
                         "And honestly? I forgot I was even wearing them.")
        self.assertClean("rhetorical self-question",
                         "And guys I literally forgot I was wearing them.")

    def test_throat_clearing(self):
        self.assertFires("throat-clearing",
                         "In today's fast-paced world, comfort matters more than ever.")
        self.assertClean("throat-clearing",
                         "My legs used to ache by noon. Not anymore.")

    def test_audience_enumeration(self):
        self.assertFires("audience enumeration",
                         "Whether you're a busy mom or a weekend athlete, these fit.")
        self.assertClean("audience enumeration",
                         "These are for anyone who's sick of their jeans by lunch.")

    def test_em_dash_cadence(self):
        self.assertFires("em-dash cadence",
                         "These move with you — from morning — to night.")
        self.assertClean("em-dash cadence",
                         "These move with you. From your 9am to your night out.")

    def test_balanced_triplet(self):
        self.assertFires("balanced triplet", "It's soft, comfortable, and durable.")
        # The doctrine's RIGHT: the triplet repeats a word, so it isn't balanced.
        self.assertClean("balanced triplet",
                         "nothing digs in, nothing gaps, and nothing needs a fix.")


class ActingNote(unittest.TestCase):
    """spoken-script-voice.md: 'Parenthetical emotion directions on dialogue
    are the writer doing the actor's job.'"""

    def test_adverb_direction_fires(self):
        self.assertIn("acting note", families("(excitedly) You're going to love this."))

    def test_action_direction_fires(self):
        self.assertIn("acting note", families("So I tried them on. (laughs) Wow."))

    def test_bracketed_voiceover_fires(self):
        self.assertIn("acting note", families("[voiceover] And that's when it clicked."))

    def test_benign_parenthetical_clean(self):
        # A spec aside, not an acting note — must not fire.
        self.assertNotIn("acting note", families("It comes two to a pack (2 pack)."))


class WrittenPauseEllipsis(unittest.TestCase):
    """spoken-script-voice.md: 'The ellipsis is not a hesitation.'"""

    def test_unicode_ellipsis_fires(self):
        self.assertIn("written pause (ellipsis)", families("Yikes… yellow pee?"))

    def test_ascii_ellipsis_fires(self):
        self.assertIn("written pause (ellipsis)", families("So I was like... no way."))

    def test_no_ellipsis_clean(self):
        self.assertNotIn("written pause (ellipsis)",
                         families("So I was like, no way."))


class StackedDeclarativeDrumbeat(unittest.TestCase):
    """spoken-script-voice.md Tell 4 / 'the stacked-declarative drumbeat':
    consecutive same-shape statements read as copy; varied stacks and
    deliberate anaphora are the human move and must pass."""

    def test_inline_drumbeat_fires(self):
        self.assertIn("stacked-declarative drumbeat",
                      families("Designed to move. Built to last. Made to fit."))

    def test_varied_fragment_stack_clean(self):
        # Jagged lengths = the praised human cadence.
        self.assertNotIn("stacked-declarative drumbeat",
                         families("Stiff. Tight in the thighs. Digging by noon."))

    def test_cross_line_drumbeat_fires(self):
        block = "Designed to move.\nBuilt to last.\nMade to fit.\n"
        self.assertIn("stacked-declarative drumbeat", doc_families(block))

    def test_cross_line_anaphora_clean(self):
        # Repeated opener = deliberate device (the 'Hi, I'm ___' concept), not a tell.
        block = "Hi, I'm the waistband.\nHi, I'm the pocket.\nHi, I'm the seam.\n"
        self.assertNotIn("stacked-declarative drumbeat", doc_families(block))

    def test_cross_line_scaffolding_clean(self):
        # Headers, timing marks, and labels are structure, not dialogue.
        block = "## Beat one\n0:03 wide shot\nHook: the opener\n"
        self.assertNotIn("stacked-declarative drumbeat", doc_families(block))


class NoFalsePositivesOnHumanCorpus(unittest.TestCase):
    """The residual-failure guard: real human-voice lines quoted verbatim from
    the doctrine must pass the whole per-line pass with zero flags."""

    HUMAN_LINES = [
        "So I want to show you. See this right here?",
        "And guys I literally forgot I was wearing them. Look. No red marks. None.",
        "He wears them all the time now. Like all the time.",
        "For reference I'm 4'11\" and 103 pounds.",
        "go pick these up... so I hope this helps.",  # note: ellipsis flag expected below
    ]

    def test_human_lines_have_no_structural_tells(self):
        # These carry no vocabulary/rhetoric/formatting tell. The one ellipsis
        # in the last line is the sole allowed exception, asserted separately.
        for line in self.HUMAN_LINES:
            fams = families(line) - {"written pause (ellipsis)"}
            self.assertEqual(fams, set(),
                             f"human line raised tells {fams}: {line!r}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
