#!/usr/bin/env python3
"""本文ファイル（\\begin{document}〜\\end{document}）にプリアンブルを付けて、
LuaLaTeX版とXeLaTeX版の .tex を作り、使えるエンジンでPDFにコンパイルする。

使い方:
    python build.py body.tex 出力名 [--outdir DIR]

出力（DIR 内）:
    出力名.tex          … LuaLaTeX + ltjsarticle 版（Overleaf 用・推奨）
    出力名_xelatex.tex  … XeLaTeX 版（ltjsarticle が無い環境用）
    出力名.pdf          … コンパイル結果
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"


def has_ltjs() -> bool:
    if not shutil.which("lualatex") or not shutil.which("kpsewhich"):
        return False
    r = subprocess.run(["kpsewhich", "ltjsarticle.cls"], capture_output=True, text=True)
    return bool(r.stdout.strip())


def compile_tex(engine: str, tex: Path) -> tuple[bool, str]:
    errors = []
    for _ in range(2):  # 目次・相互参照のため2回
        subprocess.run([engine, "-interaction=nonstopmode", "-halt-on-error", tex.name],
                       cwd=tex.parent, capture_output=True, text=True)
    log = tex.with_suffix(".log")
    text = log.read_text(encoding="utf-8", errors="replace") if log.exists() else ""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("!"):
            errors.append("\n".join(lines[i:i + 4]))
        elif "Missing character" in line:
            errors.append(line)
    ok = tex.with_suffix(".pdf").exists() and not any(e.startswith("!") for e in errors)
    return ok, "\n".join(errors[:20])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("body")
    ap.add_argument("name")
    ap.add_argument("--outdir", default=".")
    a = ap.parse_args()

    body = Path(a.body).read_text(encoding="utf-8")
    if "\\begin{document}" not in body:
        sys.exit("本文ファイルには \\begin{document} 〜 \\end{document} を含めてください")
    out = Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)

    lua_tex = out / f"{a.name}.tex"
    xe_tex = out / f"{a.name}_xelatex.tex"
    lua_tex.write_text((ASSETS / "preamble-lualatex.tex").read_text(encoding="utf-8") + "\n" + body, encoding="utf-8")
    xe_tex.write_text((ASSETS / "preamble-xelatex.tex").read_text(encoding="utf-8") + "\n" + body, encoding="utf-8")

    if has_ltjs():
        engine, tex = "lualatex", lua_tex
    elif shutil.which("xelatex"):
        engine, tex = "xelatex", xe_tex
    else:
        sys.exit("lualatex(ltjsarticle) も xelatex も見つかりません")

    ok, errs = compile_tex(engine, tex)
    pdf = tex.with_suffix(".pdf")
    if pdf.exists() and tex is xe_tex:
        pdf.replace(out / f"{a.name}.pdf")
    print(f"engine: {engine}")
    print(f"status: {'OK' if ok else 'ERROR'}")
    if errs:
        print("--- log ---\n" + errs)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
