# Geo-Academic-Toolbox


![Overview Architecture](assets/overview.png)

**English** | [中文](#中文说明)

> **Reproducible Academic Formatting Toolbox (`LaTeX` / `Markdown` → Standard Double-Spaced `DOCX`)**

A lightweight open-source toolbox for researchers to compile LaTeX / Markdown manuscripts directly into journal-ready, double-spaced `DOCX` files with automatic citations and consistent typography—eliminating manual Word formatting errors.

### Quick Start
```bash
pandoc main.md --citeproc --bibliography=refs.bib \
  --reference-doc=latex_docx/reference.docx -o manuscript_double_spaced.docx
```

---

## 中文说明

> **面向科研人员的轻量学术排版工具箱（LaTeX / Markdown → 标准两倍行距 DOCX）**

一键将 LaTeX / Markdown 源码编译为符合国际期刊投稿规范的**两倍行距 DOCX**（自动编号公式、图号与参考文献），彻底告别手工改 Word 导致的格式错乱。

---

## License & Commercial Use / 协议与商业授权

- **Open Source (AGPL-3.0)**: Free for academic, personal, and open-source use under **GNU AGPL v3.0**. Any modified version or network service deployment must also be open-sourced under AGPL-3.0.
- **Commercial License**: If your company/organization wishes to use this project in a **closed-source / proprietary** product or requires **custom deployment & consulting**, please open a GitHub Issue or contact the author for a commercial license.
- **开源协议（AGPL-3.0）**：个人学习、科研及开源项目可免费使用；任何修改、二次分发或作为网络服务部署，均须同样按 AGPL-3.0 开源。
- **商业闭源授权**：企业或机构如需**闭源商用、私有化部署或定制开发**，请通过 GitHub Issue 或作者主页联系获取商业授权。
