#!/usr/bin/env bash
# 中文逻辑稿 md -> 投稿版式 docx（pandoc + reference.docx：A4、宋体/Times 12pt、1.5 倍行距、行号、页码）
# 用法: bash md2docx_pandoc.sh 输入.md 输出.docx   （图片路径相对 md 所在目录）
set -euo pipefail
REF="$(cd "$(dirname "$0")" && pwd)/reference.docx"
d=$(cd "$(dirname "$1")" && pwd)
pandoc "$1" -f markdown+tex_math_dollars -t docx --reference-doc="$REF" --resource-path="$d" -o "$2"
echo "DOCX ok: $2"
