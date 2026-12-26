# Project Overview

This repository is a "code-based" document generation project containing the source code for a variant-based resume and Curriculum Vitae (CV) system for Foad S. Farimani, PhD. The project leverages **LaTeX** and **AsciiDoc** to produce PDFs tailored for eleven role families (listed in `data/variants.yml`), for example:
1. **v1-systems-rd:** Systems Architect, R&D Manager, and Engineering Lead.
2. **v2-software:** .NET/C# Developer and Software Architect.
3. **v3-program-mgr:** Program Manager and Project Manager.

## Building and Running

### LaTeX (PDF Generation)
The project utilizes `pdflatex` to compile the resumes and CVs. A Windows batch script (`build.cmd`) is provided in each variant subdirectory to automate the build and clean-up processes.

**Prerequisites:** [TeX Live](https://tug.org/texlive/) or [MiKTeX](https://miktex.org/) must be installed, and `pdflatex` must be accessible on your system's PATH.

**Commands:**
Navigate to the desired variant directory and execute the build script:
```cmd
cd v1-systems-rd
build.cmd
```
*Note: The script runs `pdflatex` twice to ensure all document cross-references are resolved properly, and automatically cleans up auxiliary build files (like `.aux`, `.log`, `.out`, etc.).*

### AsciiDoc
To build the AsciiDoc versions of the documents into PDFs, the `asciidoctor-pdf` Ruby gem is required.

**Commands:**
Navigate to the targeted directory and run:
```cmd
asciidoctor-pdf resume.adoc
asciidoctor-pdf cv.adoc
```

## Development Conventions

- **Master Templates:** The `/template` directory contains a starting point for new variants (`resume-onepage` and `cv-full`).
- **Variant Instantiation:** The `vN-*` folders are ready to compile. Edit the `.adoc` files, then run `python tools/adoc_to_tex.py` to write the `.tex` files.
- **Tone:** Plain first person, short and confident, without breakthrough language, internal part numbers, supplier names or grant amounts. See `docs/writing-style-guide.md`.
- **Clean Builds:** Always ensure that `build.cmd` or equivalent logic is used to delete temporary auxiliary files so that the repository remains clean and unpolluted with intermediate compilation artifacts.