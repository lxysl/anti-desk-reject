# Anti Desk Reject

中文 | [English](README.md)

## 简介

`anti-desk-reject` 是一个用于学术论文投稿前硬性风险检查的 Codex/Claude Code skill 仓库。它关注的是可能导致论文在送审前被拦下、退回或要求补材料的问题，而不是评估论文的新颖性、方法质量或实验贡献。

这个 skill 适合 AI/ML 论文在会议、期刊或 workshop 投稿前使用，尤其用于检查：

- 目标 venue 的格式、页数、匿名、补充材料、AI 使用披露等硬性要求；
- 双盲审稿中的作者身份泄露风险；
- 引用、BibTeX、DOI、arXiv ID、年份、作者和标题是否自洽；
- 可能由 AI 生成或整理时引入的虚假引用、虚假政策描述和不可验证事实；
- 投稿系统要求的伦理声明、限制声明、数据/代码可用性声明、利益冲突声明等材料是否缺失；
- PDF 元数据、源码、补充材料、仓库链接中是否包含不该暴露的信息。

## 这个仓库包含什么

- `SKILL.md`：skill 的核心说明，定义检查范围、工作流、输出格式和硬性红线。
- `references/hard-red-lines.md`：通用 desk-reject 风险清单。
- `scripts/check_references.py`：本地引用检查辅助脚本，用于提取 BibTeX 条目、正文 cite key、缺失引用、未引用条目、DOI/arXiv 线索和检索链接。
- `agents/openai.yaml`：OpenAI/Codex agent 展示信息。

## 如何安装

### 安装到 Codex

在 Codex 中直接说：

> 请帮我安装 [lxysl/anti-desk-reject](https://github.com/lxysl/anti-desk-reject)

安装完成后，你可以这样使用：

> 使用 anti-desk-reject 帮我检查这篇论文投稿到 NeurIPS 2026 main conference 前是否有硬性 desk-reject 风险。

### 安装到 Claude Code

在 Claude Code 中直接说：

> 请帮我安装 [lxysl/anti-desk-reject](https://github.com/lxysl/anti-desk-reject)

安装完成后，你可以这样使用：

> 使用 anti-desk-reject 帮我检查这篇论文投稿到 ACL 2026 main conference 前是否有匿名、引用和 AI-use disclosure 风险。

## 引用检查脚本

该脚本只使用 Python 标准库，不会联网，也不会直接证明某篇文献真实存在。它会生成结构化的引用审计线索，方便后续用 Crossref、Semantic Scholar、arXiv、deepxiv 或官方出版页面继续核验。

```bash
python3 scripts/check_references.py --bib paper.bib --manuscript main.tex --out reference_audit.json
```

典型输出包括：

- BibTeX 条目数量；
- 正文引用 key 数量；
- 正文中引用但 `.bib` 缺失的 key；
- `.bib` 中存在但正文未引用的条目；
- 缺失标题、作者、年份等基础字段的条目；
- DOI、arXiv、URL 等可核验标识符；
- Crossref、Semantic Scholar、arXiv 和 deepxiv 的检索入口。

## 使用边界

这个 skill 不判断论文是否“足够好”，也不评价方法创新性、实验充分性、SOTA 是否成立或 related work 是否完整。它只检查投稿前必须先处理的硬性合规、完整性和真实性风险。
