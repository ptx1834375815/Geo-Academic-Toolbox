# Geo-Academic-Toolbox

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-142B44.svg)](LICENSE)
[![Pandoc + LaTeX](https://img.shields.io/badge/Pipeline-Single--Source_Publishing-1E4E79.svg)]()
[![Journals: AGU / Elsevier / GB](https://img.shields.io/badge/Styles-AGU%20%7C%20Elsevier%20%7C%20GB--T_7714-2F3E4E.svg)]()

**English** | [中文文档](#中文文档)

![Overview Architecture](assets/overview.png)

> **Write once in clean LaTeX or Markdown. Compile journal-ready PDFs and double-spaced DOCX manuscripts in one command—zero broken equations, zero formatting drift.**

### Why Geo-Academic-Toolbox? (Before vs After)

| Pain Point | Manual Word Editing | Geo-Academic-Toolbox |
|---|---|---|
| **Equations & Cross-Refs** | Broken OMML blocks, mismatched Figure numbers | **Automated numbering** via LaTeX/Pandoc + `citeproc` |
| **Journal Styling** | Hours spent tweaking margins, line spacing, and CSL | Built-in **2.0x double-spaced `reference.docx`** + AGU/Elsevier/GB-T 7714 CSL |
| **Version Control** | Binary `.docx` diffs impossible to audit | Plain-text `.tex`/`.md` source, 100% Git-friendly |

### Quick Start
```bash
cd latex_docx
pandoc manuscript.md --citeproc --bibliography=refs.bib   --reference-doc=reference.docx -o manuscript_double_spaced.docx
```

---

## 中文文档

> **科研人告别手工调 Word：一份干净的 LaTeX / Markdown 源码，一键编出符合国际期刊规范的两倍行距 DOCX 与 PDF。**

### 核心包含
- `latex_docx/reference.docx`：预置学术排版样式的 Word 参考模板；
- `latex_docx/csl/`：内置 **AGU**、**Elsevier Harvard** 与 **中国国标 GB/T 7714-2015** 参考文献样式；
- `latex_docx/md2docx_pandoc.sh` & `pre_docx.py`：一键预处理与编译脚本，彻底杜绝手工改稿导致的公式截断、图号错乱与格式漂移。

---

## Ecosystem / 配套开源生态

| Repository | Role | Positioning |
|---|---|---|
| **[Research-Agent-Hub](https://github.com/ptx1834375815/Research-Agent-Hub)** | Multi-Agent Research OS | 4-layer LLM orchestrator (`tmux` + `aoe` + Feishu + Failover) |
| **[Voice-LifeCoach](https://github.com/ptx1834375815/Voice-LifeCoach)** | Digital Secretary (数字秘书) | 24/7 voice capture → personal `History` → 30-min proactive coaching |
| **[Geo-Academic-Toolbox](https://github.com/ptx1834375815/Geo-Academic-Toolbox)** | Publishing Pipeline | Single-source `LaTeX/Markdown → Double-Spaced DOCX & PDF` |

## License & Commercial Use / 开源协议与商业授权

- **Open Source (`AGPL-3.0-only`)**: Free for academic, personal, and open-source use. Any modified version or network service deployment must also be open-sourced under AGPL-3.0.
- **Commercial License**: For closed-source commercial use, private deployment, or enterprise consulting, please open a GitHub Issue to request a commercial license.
