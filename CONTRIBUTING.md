# Contributing

The most useful contribution is keeping a venue's rules current.

## Update a venue

1. Open the venue's own call for papers or author guidelines. Blogs and
   deadline trackers do not count.
2. Edit that venue's block in `skills/camera-ready/references/venues.md`.
   Quote the page's own words for each rule and keep the link on the line.
3. Update the "page read" note in the block's heading with the year of the
   page and the date you read it.
4. If the pages do not state something, write "not found". Do not guess.
5. If the change affects the shared rules in `SKILL.md`, update them too.

## Add a venue

Copy an existing block and fill the same ten lines: page limit, required
sections, appendix, anonymity and preprints, desk-rejection reasons, AI-use
policy, camera-ready, other tracks, reviewing duties, dates and time zone.

## Change the skill or the lint

- Keep `SKILL.md` short. Detail belongs in `references/`.
- Advice in the section checks should be something at least three of the
  guides in `references/guides.md` say.
- A new lint rule needs a failing and a passing line in the self-test.
- Run `python3 tests/check.py` before opening a pull request.
