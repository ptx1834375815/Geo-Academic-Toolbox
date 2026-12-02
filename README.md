# Geo-Academic-Toolbox

> **Reproducible Academic Writing & Formatting Toolbox (`LaTeX` / `Markdown` → Standard Double-Spaced `DOCX`)**
>
> 面向科研人员的轻量开源工具箱：一键将 LaTeX / Markdown 源码编译为符合国际期刊投稿规范的**两倍行距 DOCX**，彻底告别手工改 Word 导致的公式断裂与格式错乱。

## 包含模块
- `latex_docx/`：标准 `reference.docx` 模板、`pandoc` 一键转换脚本与预处理工具。

## 快速使用
```bash
pandoc main.md --citeproc --bibliography=refs.bib \
  --reference-doc=latex_docx/reference.docx -o manuscript_double_spaced.docx
```
