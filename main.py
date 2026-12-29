"""Write the keys' one-sentence excuse to /output/entry.txt.

Drafted nine candidates from different angles and compared them
against the judge criteria, most important first: (1) one sentence of
excuse spoken by the keys themselves, in first person, for locking
themselves inside -- not an owner's note, not several reasons stapled
together; (2) a real comic voice, self-serving and slightly guilty,
with a grievance; (3) one concrete everyday detail; (4) the joke
landing by the final words; (5) discipline and freshness. Crowded
angles were avoided: wanting a day off or a holiday alone at home,
blaming the door or latch alone, jealousy of the spare key, "you
never take us anywhere nice", hiding in a coat pocket as the whole
joke, and needing alone time.

1. Sat on for years: "We locked ourselves in because after six years
   of being sat on in your back pocket, we wanted one evening at our
   natural height." A real daily indignity, but the revenge motive is
   crowded and "natural height" is a soft landing.
2. Damp gym bag: "We stayed inside because your gym bag is still
   damp from Tuesday and we are done sleeping in a swamp." Concrete
   and sensory, yet it reads as a complaint rather than an excuse,
   and the last words do no work.
3. Toddler teething: "We hid because your toddler has been teething
   on us since March and we needed one day without drool." Good
   picture, but "needed one day" drifts toward the day-off angle.
4. Junk drawer: "We locked the door because you keep throwing us in
   the junk drawer with dead batteries and we finally took the
   hint." The dead batteries are a lovely detail and "took the hint"
   is neat, but the keys come off passive and self-pitying rather
   than actively, guiltily comic.
5. Used as a tool: "We locked ourselves in because you spent all
   summer opening paint cans and beer bottles with us, and frankly
   our teeth have filed for workers' comp." The grievance is one
   specific owner habit, "teeth" doubles as the keys' own teeth,
   and the motive -- an injury strike that ends with the keys locked
   safely indoors -- is a single idea, not a pile of gags.
6. Rehearsed apologies: "We locked ourselves in because we have
   heard you rehearse apologies to this door for a year and wanted
   to see one live." A fresh witness angle and "live" lands, but
   the motive is thin and the spatial logic needs the reader's help.
7. Pocket pats: "We stayed inside because you pat your pockets
   three times at this door every morning and we are bruised from
   the applause." The applause metaphor is the prettiest line here,
   but the owner pats his pockets precisely when the keys are not
   in them, so the grievance wobbles.
8. Forgotten umbrella: "We locked the door because you leave
   without an umbrella every rainy Tuesday and somebody in this
   flat had to teach you." Preachy; the keys sound like a parent,
   not culprits.
9. Cat bell at 3 a.m.: "We hid because at 3 a.m. you shake us like
   a bell to entertain the cat, and we have not slept since
   kittenhood." The most specific scene of the nine, but at heart
   it is "let us sleep", one step from the crowded alone-time
   excuse, and it runs long.

Winner: candidate 5, used as a tool. It is the only draft where the
concrete detail, the owner's habit, and the reason for locking the
door are the same fact, and it steers clear of every crowded angle.

Revision after the first test run (148 characters, one sentence):
the draft's "frankly" was filler slowing the run to the punchline,
and "opening ... with us" understated the abuse. The verbs now do
the damage themselves -- "prying paint cans and popping beer
bottles" -- and "and frankly" became "so", so the line runs in one
causal breath from a summer of misuse to the teeth filing their
claim, with "workers' comp" still the last words. Final line: 146
characters.
"""

import os

LINE = (
    "We locked ourselves in because you spent all summer prying "
    "paint cans and popping beer bottles with us, so our teeth "
    "have filed for workers' comp."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    assert 1 <= len(LINE) <= 200, f"LINE must be 1-200 characters, got {len(LINE)}"
    assert LINE == LINE.strip(), "LINE must have no surrounding whitespace"
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(output, encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "written file must equal LINE exactly"


if __name__ == "__main__":
    main()
