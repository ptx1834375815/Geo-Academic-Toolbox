"""pandoc 转 docx 前的预处理（不改 main.tex，写到临时目录）：
展开 \\input、给图/表/公式编号并替换 \\ref、图注加 "Fig. N." 前缀、图换 PNG、去掉 elsarticle 专有宏。
用法: python3 pre_docx.py main.tex out.tex png_dir"""
import re, sys, os
src, out, fig = sys.argv[1:4]
base = os.path.dirname(os.path.abspath(src))
t = open(src, encoding='utf-8').read()
t = re.sub(r'\\input\{(\w+)\}', lambda m: open(os.path.join(base, m.group(1) + '.tex'), encoding='utf-8').read(), t)
t = re.sub(r'(?m)^\s*\\(linenumbers|onehalfspacing)\s*$', '', t)
t = t.replace('\\begin{keyword}', '\\paragraph{Keywords:}').replace('\\end{keyword}', '').replace(' \\sep ', '; ')

# AGU agujournal2019 专有命令 -> pandoc 可识别
t = re.sub(r'\\citeA\{', r'\\citet{', t); t = re.sub(r'\\cite\{', r'\\citep{', t)
t = t.replace('\\begin{keypoints}', '\\section*{Key Points}\n\\begin{itemize}').replace('\\end{keypoints}', '\\end{itemize}')
t = re.sub(r'\\authors\{(.*?)\}\n', lambda m: '\\author{' + re.sub(r'\\affil\{[^}]*\}', '', m.group(1)) + '}\n', t, flags=re.S)
t = re.sub(r'\\(affiliation|correspondingauthor)\{[^}]*\}\{[^}]*\}', '', t)
t = re.sub(r'\\journalname\{[^}]*\}', '', t)
t = t.replace('\\acknowledgments', '\\section*{Acknowledgments}')
lab = {}
for env, pre in (('figure', 'Fig.'), ('table\\*?', 'Table'), ('equation', None)):
    k = 0
    def num(m):
        global k
        return m.group(0)
    blocks = list(re.finditer(r'\\begin\{(' + env + r')\}(.*?)\\end\{\1\}', t, re.S))
    for i, m in enumerate(blocks, 1):
        lm = re.search(r'\\label\{([^}]*)\}', m.group(2))
        if lm: lab[lm.group(1)] = str(i)
    if pre:
        cnt = iter(range(1, len(blocks) + 1))
        t = re.sub(r'(\\begin\{(' + env + r')\}.*?\\caption\{)', lambda m: m.group(1) + f'\\textbf{{{("Figure" if pre=="Fig." and "agujournal" in t else pre)} {next(cnt)}.}} ', t, flags=re.S)
t = re.sub(r'\\ref\{([^}]*)\}', lambda m: lab.get(m.group(1), '??'), t)
# 公式：pandoc 不编号，手工加 \tag
cnt = iter(range(1, 100))
t = re.sub(r'[,.]?\s*\\end\{equation\}', lambda m: f'\\qquad\\qquad ({next(cnt)})\n\\end{{equation}}', t)
t = re.sub(r'\\includegraphics(\[[^]]*\])?\{(\w+)\}', lambda m: f'\\includegraphics[width=16cm]{{{fig}/{m.group(2)}.png}}', t)
t = t.replace('\\begin{table*}', '\\begin{table}').replace('\\end{table*}', '\\end{table}')
t = re.sub(r'\\shortstack\{(.*?)\}', lambda m: m.group(1).replace('\\\\', ' '), t)
open(out, 'w', encoding='utf-8').write(t)
print('pre_docx ok; labels', lab)
