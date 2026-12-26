#!/usr/bin/env python3
"""Write each .tex file from its .adoc file, so the two always say the same.

Only the small part of AsciiDoc used in this repository is supported: title,
tagline, contact line, sections, jobs, bullets, paragraphs and the skills table.

    python tools/adoc_to_tex.py            write every .tex file
    python tools/adoc_to_tex.py --check    fail if a .tex file is out of date
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ESCAPES = {"&": r"\&", "%": r"\%", "#": r"\#", "$": r"\$", "_": r"\_"}
INLINE = re.compile(
    r"mailto:(?P<mail>[^\[\s]+)\[\]"
    r"|(?P<url>https?://[^\[\s]+)\[(?P<label>[^\]]*)\]"
    r"|(?<!\w)\*(?P<bold>[^*]+)\*(?!\w)"
    r"|(?<!\w)_(?P<italic>[^_]+)_(?!\w)"
)

PREAMBLE = r"""%% Generated from %(source)s by tools/adoc_to_tex.py. Edit the .adoc file instead.
\documentclass[%(size)s,a4paper]{article}
\usepackage[margin=%(margin)s]{geometry}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{xcolor}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{microtype}
\usepackage{tabularx}
\usepackage{fancyhdr}
\usepackage{hyperref}

\definecolor{accent}{HTML}{123A63}
\hypersetup{colorlinks=true,urlcolor=accent,linkcolor=accent,pdftitle={%(title)s},pdfauthor={Foad S. Farimani}}
\titleformat{\section}{\large\bfseries\color{accent}}{}{0em}{}[\titlerule]
\titlespacing*{\section}{0pt}{12pt}{5pt}
\setlist[itemize]{nosep,itemsep=2pt,left=0pt,label=\textbullet,topsep=3pt}
\pagestyle{%(pagestyle)s}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[C]{\footnotesize Foad S. Farimani, page \thepage}
\setlength{\parindent}{0pt}
\raggedbottom
%% Start a new page when fewer than #1 lines are left, so a job stays with its text.
\newcommand{\keeplines}[1]{\par\ifdim\dimexpr\pagegoal-\pagetotal<#1\baselineskip\newpage\fi}

\begin{document}
"""


def escape(text: str) -> str:
    return "".join(ESCAPES.get(ch, ch) for ch in text)


def inline(text: str) -> str:
    out: list[str] = []
    pos = 0
    for m in INLINE.finditer(text):
        out.append(escape(text[pos : m.start()]))
        pos = m.end()
        if m["mail"]:
            out.append(rf"\href{{mailto:{m['mail']}}}{{{escape(m['mail'])}}}")
        elif m["url"]:
            url = m["url"].replace("%", r"\%").replace("#", r"\#")
            out.append(rf"\href{{{url}}}{{{escape(m['label'] or m['url'])}}}")
        elif m["bold"]:
            out.append(rf"\textbf{{{escape(m['bold'])}}}")
        else:
            out.append(rf"\textit{{{escape(m['italic'])}}}")
    out.append(escape(text[pos:]))
    return "".join(out)


def split_date(line: str) -> tuple[str, str]:
    left, _, right = line.rpartition(" | ")
    return left, right


def convert(path: Path) -> str:
    lines = [
        line.rstrip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if not line.startswith("//")
    ]
    title = next(line[2:] for line in lines if line.startswith("= "))
    is_cv = path.stem.startswith("cv")
    out = [
        PREAMBLE
        % {
            "source": path.name,
            "size": "11pt" if is_cv else "10pt",
            "margin": "0.75in" if is_cv else "0.7in",
            "title": escape(title),
            "pagestyle": "fancy" if is_cv else "empty",
        }
    ]

    body = [line for line in lines if not re.match(r"^(= |:\S+:)", line)]
    first_section = next(i for i, line in enumerate(body) if line.startswith("== "))
    head = [line for line in body[:first_section] if line]
    out.append(rf"""\begin{{center}}
 {{\LARGE\bfseries {escape(title)}}} \\[4pt]""")
    for i, line in enumerate(head):
        size = r"\small" if i == 0 else r"\footnotesize"
        text = inline(line).replace(" | ", r"~$\mid$ ")
        out.append(rf" {{{size} {text}}}" + (r" \\[3pt]" if i < len(head) - 1 else ""))
    out.append(r"\end{center}")

    in_list = in_table = False
    job: str | None = None
    for line in body[first_section:]:
        if in_list and not line.startswith("* "):
            out.append(r"\end{itemize}")
            in_list = False
        if not line or line.startswith("[cols"):
            continue
        if line == "|===":
            out.append(
                r"\end{tabularx}"
                if in_table
                else r"\begin{tabularx}{\textwidth}{@{}>{\raggedright\arraybackslash}p{0.2\textwidth}>{\raggedright\arraybackslash}X@{}}"
            )
            in_table = not in_table
        elif in_table:
            key, value = (cell.strip() for cell in line[1:].split("|", 1))
            out.append(rf" {inline(key)} & {inline(value)} \\[2pt]")
        elif line.startswith("== "):
            out.append(rf"\section{{{escape(line[3:])}}}")
        elif line.startswith("=== "):
            job = line[4:]
        elif job is not None:
            role, _, employer = job.partition(", ")
            context, dates = split_date(line)
            space = "" if out[-1].startswith(r"\section") else r"\keeplines{5}\vspace{6pt}" + "\n"
            out.append(
                rf"{space}\textbf{{{escape(role)}}}, {escape(employer)} \hfill {escape(dates)} \\"
                "\n"
                rf"{{\small {inline(context)}}}"
            )
            job = None
        elif line.startswith("* "):
            if not in_list:
                out.append(r"\begin{itemize}")
                in_list = True
            out.append(rf" \item {inline(line[2:])}")
        elif line.endswith(" +") or " | " in line:
            text, dates = split_date(line.removesuffix(" +"))
            out.append(rf"{inline(text)} \hfill {escape(dates)}" + (r" \\" if line.endswith(" +") else ""))
        else:
            out.append(inline(line))
    if in_list:
        out.append(r"\end{itemize}")
    out.append("\n\\end{document}\n")
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare only, write nothing")
    args = parser.parse_args()

    stale: list[str] = []
    for source in sorted([*ROOT.glob("v*-*/*.adoc"), *ROOT.glob("template/*.adoc")]):
        target = source.with_suffix(".tex")
        text = convert(source)
        if target.exists() and target.read_text(encoding="utf-8") == text:
            continue
        stale.append(str(target.relative_to(ROOT)))
        if not args.check:
            target.write_text(text, encoding="utf-8")

    if args.check and stale:
        print("FAIL: these .tex files do not match their .adoc file:")
        print("\n".join(f"  {name}" for name in stale))
        print("Run: python tools\\adoc_to_tex.py")
        return 1
    print("Result: PASS" if args.check else f"Wrote {len(stale)} file(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
