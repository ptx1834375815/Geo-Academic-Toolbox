#!/usr/bin/env bash
# 一键构建：main.tex -> main.pdf（latexmk）+ main_EG.docx（pandoc）
# 依赖：pandoc ≥3, TeX Live（texlive-latex-extra texlive-publishers texlive-science）, python3-docx
set -euo pipefail
cd "$(dirname "$0")"
FIG=../figs/EG     # PNG/TIFF 所在目录（docx 用 PNG，PDF 用 figures/*.pdf）

# 1) PDF
if command -v latexmk >/dev/null; then
  latexmk -pdf -g -interaction=nonstopmode -quiet main.tex && echo "PDF ok: main.pdf"
fi

# 2) 参考模板（只生成一次）：A4、Times New Roman 12pt、1.5 倍行距、行号、页码
[ -f reference.docx ] || python3 make_reference_docx.py

# 3) docx：图换 PNG、去掉 elsarticle 特有宏，pandoc 原生公式(OMML) + citeproc(Elsevier Harvard)
tmp=$(mktemp -d)
python3 pre_docx.py main.tex "$tmp/main.tex" "$(cd $FIG && pwd)"
cp refs.bib "$tmp/"; ls table*.tex >/dev/null 2>&1 && cp table*.tex "$tmp/" || true
( cd "$tmp" && pandoc main.tex -f latex -t docx \
    --citeproc --bibliography=refs.bib --csl="$OLDPWD/elsevier-harvard.csl" \
    --reference-doc="$OLDPWD/reference.docx" \
    --resource-path=".:$OLDPWD" -M link-citations=false \
    -o "$OLDPWD/main_EG.docx" )
echo "DOCX ok: main_EG.docx"
