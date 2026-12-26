# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Is

A variant-based resume/CV document system producing role-targeted PDFs from LaTeX and AsciiDoc sources. Each `vN-*` folder is a self-contained, buildable variant tailored to a specific job family. `template/` holds a plain starting point for a new variant.

## Build Commands

Build a single variant (makes both the AsciiDoc and the LaTeX PDFs):
```cmd
cd v1-systems-rd && build.cmd
```

Write the `.tex` files after editing an `.adoc` file:
```cmd
python tools\adoc_to_tex.py
```

Validate wording + build all variants:
```cmd
build_all.cmd
```

Run quality gates without building:
```cmd
python tools\detect_cv_slop.py v1-systems-rd v2-software v3-program-mgr v4-mechanical-lead v5-mechatronics-systems v6-surface-treatment-materials v7-semiconductor-equipment v8-rd-innovation-manager v9-medical-robotics-research v10-robotics-hardware v11-independent-consultant
python tools\validate_claims.py v1-systems-rd v2-software v3-program-mgr v4-mechanical-lead v5-mechatronics-systems v6-surface-treatment-materials v7-semiconductor-equipment v8-rd-innovation-manager v9-medical-robotics-research v10-robotics-hardware v11-independent-consultant
```

Verify PDF output:
```cmd
pdfinfo v1-systems-rd\resume.pdf
pdftotext v1-systems-rd\resume.pdf -
```

Prerequisites: `asciidoctor-pdf` (Ruby gem), `miktex`/`pdflatex` (for LaTeX mode), `poppler` (for PDF inspection).

## Architecture

**Data layer** (`data/`): JSON files treated as YAML by the Python tools.
- `claims.yml` - evidence ledger mapping claims to allowed variants and public-safe phrasing. Every metric or strong verb in a bullet must trace to a claim here.
- `variants.yml` - variant registry with target roles and lead evidence across all 11 implemented variants (`v1` through `v11`).
- `vocabulary_blocklist.yml` - forbidden phrases, weak opening verbs, verbs requiring evidence, and patterns for claims that were taken out.
- `vocabulary_allowlist.yml` - approved technical terms (semiconductor equipment domain).
- `docs/linkedin-profile.md` - ready-to-paste LinkedIn positioning kit synchronized with the 11 variants.

**Quality gates** (`tools/`): `build_all.cmd` runs these before building.
- `adoc_to_tex.py --check` — fails if a `.tex` file does not match its `.adoc` file.
- `detect_cv_slop.py` — fails on forbidden phrases, fails on retired claims (motor speed, grant amounts, customer part numbers), warns on very short or weak bullets, detects missing compound-adjective hyphens (e.g. "MRI compatible" → "MRI-compatible"), and fails if any resume is missing an Education section. Scans `.tex`, `.adoc`, `.md` files.
- `validate_claims.py` — fails on forbidden phrases and unknown DOIs, warns on unlinked metrics and overclaim verbs missing evidence mappings. Uses claim markers (n-gram matching) to verify bullets tie back to `claims.yml`.

**Theme** (`theme/`): `resume-theme.yml` and `cv-theme.yml` are asciidoctor-pdf theme files. Resume uses 9.2pt and must stay one page; if it doesn't fit, cut text instead of shrinking the font. CV uses 9.8pt. Both embed Latin Modern Roman from `theme/fonts/`.

**Build system**: Each variant's `build.cmd` runs `asciidoctor-pdf` with the appropriate theme, then `pdflatex` twice, and cleans aux files. `build_all.cmd` runs both validators first, then iterates all variant folders.

## Content Rules

- **Tone**: plain first person, short and confident. Say what Foad led, invented or won and what came of it. No breakthrough language, no internal part numbers, customer machine types, supplier names or grant amounts, no hedging about the CV itself. See `docs/writing-style-guide.md`.
- **Claims-first workflow**: add/update a claim in `data/claims.yml` before writing a bullet with a metric, ownership verb, or customer/program reference. Run both validators after editing.
- **Evidence levels**: `verified` (safe for resume), `probable` (conservative wording), `needs-confirmation` (keep out of public resumes), `private/internal` (never publish).
- **Vocabulary**: never use forbidden phrases from `vocabulary_blocklist.yml`. Don't open bullets with `involved in`, `participated in` or `responsible for`.
- **One-page resumes must stay one page.** Current role: max 4 bullets. Previous: max 3. CVs may be longer but are still a selection.
- **Variant naming**: `vN-short-target` (e.g., `v4-mechanical-lead`). File names inside variants are always `resume.*` and `cv.*`.
- **Compound adjectives**: hyphenate before nouns — `MRI-compatible`, `review-ready`, `tolerance-sensitive`, `CAD-facing`. The slop detector enforces this.
- **Publication/patent titles**: never alter. Copy exactly as published. If IEEE uses "MRI-Compatible", keep it.
- **.tex/.adoc sync**: every variant has both sources; they must match. The `.adoc` is the source of truth; `tools/adoc_to_tex.py` writes the `.tex`.
- **No AI meta-language**: never write phrases like "evidence spans", "adoption claims", "contribution scope should remain" — these are internal authoring notes, not resume content. The forbidden-phrases list blocks common offenders.
- **Every resume must include "Dutch citizen"** in the contact line and an **Education section**. The slop detector enforces Education.

## Commit Style

Conventional Commits: `feat:`, `fix:`, `docs:`. PR summaries should name affected variants, build commands run, and whether PDFs changed.

## Sensitive Content

Resume/CV content is personal data. Do not add private contact details, unreleased employer information, or confidential program codes unless explicitly approved for publication. Do not disclose evidence source paths (which point to local portfolio files) in any public output.
