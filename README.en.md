[日本語](README.md) | English

# exam-study-notes — A Claude skill that turns lecture materials and past exams into study notes

Give Claude your lecture materials (slides or handouts as PDFs) and past exam papers (PDFs,
including photos converted to PDF), and it writes **exam study notes** that explain the course
content in LaTeX and compiles them to PDF.
Parts of the material that appeared in past exams, or are closely related to them, are marked
with **colored boxes**, so you can see at a glance where to focus.

It is designed for undergraduate STEM courses, starting with materials science.

## Features

- **Follows your materials**: The notes have one part per document and go through it in page order. Each section heading cites its source, e.g. "Material ①, slides 20, 33–35".
- **Three kinds of colored boxes**
  - Red: **Asked** (the content was asked directly in a past exam)
  - Blue: **Related** (same ideas, but slightly beyond the material or applied to something else)
  - Gray: **Supplement** (explanations not found in the material)
- **Exam mapping table**: At the start, a table lists every sub-question with its content, classification, relevant material, and the matching section of the notes.
- **Explanations, not an answer key**: Claude does not solve past exam questions or write model answers. If you include answer files, it won't read them.
- **Accuracy first**: Conditions and approximations are never dropped, and missing steps are filled in where the material only shows results. Anything outside the material goes into supplement boxes.
- **Figures redrawn in TikZ**: Figures based on experimental data are labeled as schematic.
- **Works with photographed exams**: Every PDF is read as page images, so scans without a text layer are fine.

## How to use

1. Add this skill to Claude (see "Installation" below).
2. Upload the PDFs of your lecture materials and past exams, and ask something like "Make exam study notes from these materials and past exams."
   If a connector such as Google Drive is set up, you can tell Claude where the files are instead. Claude will then show you the list of files and how it plans to use them before it starts reading.
3. You get a PDF and the LuaLaTeX version of the .tex source.

## Language

The skill's instructions are written in Japanese, and the notes are written in Japanese by default.
If you want notes in English, ask for it when you make the request. Note that the LaTeX
preambles are set up for Japanese documents.

## Requirements

This skill assumes Claude can run code. It uses:

- Python 3.9 or later (`scripts/build.py`)
- poppler-utils (`pdfinfo`, `pdftoppm`)
- TeX Live: LuaLaTeX with `ltjsarticle` (recommended), or XeLaTeX with Japanese fonts.
  If `ltjsarticle` is not available, the XeLaTeX version is used automatically.

The .tex file you receive also compiles on Overleaf (set Compiler to LuaLaTeX in the Menu and Recompile).

## Folder structure

```
exam-study-notes/
├── SKILL.md                    … instructions for Claude
├── scripts/build.py            … adds the preamble, writes the .tex files, and compiles the PDF
└── assets/
    ├── preamble-lualatex.tex   … for LuaLaTeX + ltjsarticle (defines the colored boxes and source commands)
    └── preamble-xelatex.tex    … for XeLaTeX
```

## Installation

The `exam-study-notes/` folder is a complete skill on its own. Include `scripts/` and `assets/`, not just `SKILL.md`.

- **Claude app (claude.ai)**: Zip the `exam-study-notes` folder and upload it as a skill.
- **Claude Code**: Place the `exam-study-notes` folder in your skills directory (e.g. `~/.claude/skills/`).

Installation steps may change, so check Anthropic's official documentation for the latest instructions.

## Notes

- Lecture materials and past exams are copyrighted by the instructors or universities that made them. Be careful about how the materials are handled if you publish or share notes you create.
- Claude's explanations and classifications can be wrong. Verify important points against your materials or textbooks.

## License

[MIT License](LICENSE)
