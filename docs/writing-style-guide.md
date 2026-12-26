# Writing Style Guide

Write in plain first person, the way Foad would tell a colleague what he did. Be confident: say clearly what he led, invented or won, and give the good results. Don't sell it as a breakthrough, and don't bury it in detail.

## Preferred Bullet Pattern

One or two ordinary sentences: what he did, and what came of it. Someone outside the field should be able to follow it.

## Good Examples

- Found out why a set of leaf springs kept breaking too early: wire cutting (EDM) leaves a thin damaged layer on the surface. Polishing it off and hardening the surface doubled their life, and ASML's engineers credited me with the idea.
- Invented PneuAct, a 3D-printed stepper motor that runs on air and works inside MRI scanners.
- Co-wrote the winning proposal for MURAB, a Horizon 2020 project, and served as its deputy coordinator and interim project manager.

## Avoid

- Internal part numbers, machine types and project names of customers, supplier names, and customers' failure data.
- Grant amounts, counts of small things, and numbers that sources disagree on. One or two good public numbers are fine.
- Hedging and footnotes about the CV itself. Leave a doubtful detail out instead.
- Inflated adjectives: `groundbreaking`, `pioneering`, `visionary`, `world-class`.
- Empty business phrases: `synergy`, `transformational`, `innovative solutions`.
- AI meta-language that describes the resume itself: `evidence spans`, `adoption claims`, `contribution scope should remain`, `keeping claims conservative`. These are internal authoring notes, not resume content.
- Claiming institutional adoption when the evidence only supports introduction, proposal, or limited adoption.
- Listing every project in every resume. Select what fits the target role.
- Vague nouns like `habits` when you mean `workflows`, `tooling`, or `pipelines`.

## Compound Adjectives

Hyphenate compound adjectives before nouns: `MRI-compatible`, `review-ready`, `tolerance-sensitive`, `CAD-facing`. The slop detector enforces this.

## Publication and Patent Titles

Never alter a published paper or patent title. Copy the exact title as it appears in IEEE, WIPO, or the official publication. If a title uses `MRI-Compatible` (with hyphen), keep it; if it uses `MRI Compatible` (without), keep that.

## .tex / .adoc Consistency

Every resume and CV has both a `.tex` and `.adoc` source. These must contain the same content (sections, bullets, contact details). The `.adoc` is the default build path. Edit the `.adoc` file only, then run `python tools\adoc_to_tex.py`, which writes the `.tex` files.

## Required Sections in Resumes

Every resume (one-page) must include: header with Dutch citizen, Profile, Experience, Education, and Skills. Missing Education is a validator failure.

## Resume Density

- One-page resumes should stay one page.
- Current role: maximum 4 bullets.
- Previous role: maximum 3 bullets.
- Skills: grouped rows, not a keyword flood.
- CVs may hold more detail, but should still be a selection, not a list of everything.
