# 文献检索与证据核验 Skill

`retrieve-and-verify-literature` 是一个面向科研写作的 Codex skill，用于把文献发现、合法全文获取、全文核读和逐条论点核验连接成可追溯的证据链。

## 核心能力

- 优先盘点项目已有 PDF 和 Zotero 文献，减少重复下载；
- 通过 DOI、标题和作者年份进行去重与元数据核对；
- 使用开放获取、官方出版商 API 或用户已有的机构订阅合法获取全文；
- 区分 `metadata-only`、`abstract-read`、`full-text-read` 和 `relevant-passage-verified`；
- 为论文论点记录页码、章节、图表或补充材料等精确定位信息；
- 输出文献清单、下载日志、claim–evidence matrix、BibTeX/RIS 记录及未解决证据缺口；
- 审计 PDF 的文件签名、页数、可读性和重复文件。

## 目录结构

```text
retrieve-and-verify-literature/
├── SKILL.md                       # 主工作流和强制规则
├── agents/openai.yaml            # Codex 界面元数据
├── references/evidence-records.md # 证据记录字段与模板
├── references/tooling.md          # Zotero、ScanSci PDF 等工具路由
└── scripts/audit_pdfs.py          # PDF 批量审计脚本
```

## 安装

将整个目录克隆或复制到本机的 skill 目录，例如：

```powershell
git clone https://github.com/JackieLiang1111/retrieve-and-verify-literature.git "$HOME\.agents\skills\retrieve-and-verify-literature"
```

重启或刷新 Codex 后，即可在请求中调用：

```text
$retrieve-and-verify-literature 检索并核验与 WAAM 高强钢断裂建模相关的近期文献。
```

## PDF 审计脚本

脚本仅依赖 Python 标准库即可完成基础签名与哈希检查；安装 `pypdf` 后还可读取页数、加密状态和 PDF 元数据。

```powershell
python scripts/audit_pdfs.py "C:\path\to\References" --output "C:\path\to\pdf_audit.csv"
```

## 科研与合规边界

- 摘要和搜索片段只用于筛选，不能作为详细机制、数值或因果结论的证据；
- 论文实质性论点必须基于实际打开并核验过的全文，并记录精确定位信息；
- 仅使用本地文件、Zotero、开放获取、官方 API、机构订阅或用户已登录的合法浏览器会话；
- 不使用 Sci-Hub、凭据绕过、CAPTCHA 规避或其他未授权获取方式；
- API key、institutional token、密码和会话信息只在本机安全配置，不应写入项目、日志或聊天；
- 不自动修改 Zotero，除非用户明确要求写入或导入。

## 推荐前置工具：ScanSci PDF

本 skill 的在线全文获取与下载流程主要调用 [ScanSci PDF](https://github.com/Rimagination/scansci-pdf)。多数用户应先安装并检查该工具：

```powershell
python -m pip install --upgrade scansci-pdf
scansci-pdf check
```

如需机构登录、WebVPN/CARSI/EZProxy 或可见浏览器流程，可按上游文档安装相应的可选依赖。安装 ScanSci PDF 并不代表启用其全部来源：本 skill 只允许开放获取、官方出版商 API、机构订阅及用户授权的浏览器会话等合法路径，并优先使用 `legal_only`；不会调用 Sci-Hub、灰色来源或访问控制绕过选项。

## 致谢与引用

感谢 [Rimagination/scansci-pdf](https://github.com/Rimagination/scansci-pdf) 提供论文检索、合法全文获取、机构访问和引文导出等基础能力。ScanSci PDF 采用 Apache License 2.0；本 skill 与该上游项目相互独立。

如在研究工作中使用本 skill，并且全文获取依赖 ScanSci PDF，请同时致谢并引用上游软件。上游目前未提供 `CITATION.cff`，可按实际使用版本采用以下格式：

```text
Rimagination. (2026). ScanSci PDF (Version 1.7.1) [Computer software].
GitHub. https://github.com/Rimagination/scansci-pdf
```

BibTeX 示例：

```bibtex
@misc{rimagination_scansci_pdf_2026,
  author       = {{Rimagination}},
  title        = {ScanSci PDF},
  year         = {2026},
  version      = {1.7.1},
  howpublished = {Computer software},
  url          = {https://github.com/Rimagination/scansci-pdf}
}
```

如果安装的是其他版本，请将版本号和年份替换为实际使用的软件版本及其发布日期。

## 引用本 skill

仓库根目录提供机器可读的 [`CITATION.cff`](CITATION.cff)。该文件进入默认分支后，GitHub 会显示 **Cite this repository**，并自动生成 APA 和 BibTeX 引用。若全文获取实际使用了 ScanSci PDF，请同时按照上一节引用上游项目。

## 其他可选工具

- Zotero Desktop：本地文献检索、附件与全文读取；
- Crossref、OpenAlex、Web of Science 或 Scopus：元数据、发现与引用关系核查；
- `pypdf`：增强 PDF 审计。

本 skill 强调证据强度、可迁移性限制和不可访问全文的明确标注，避免把未读文献或相似材料的结果误写为已验证事实。

## 许可证

Copyright 2026 Zeqi Liang.

本项目采用 [Apache License 2.0](LICENSE)。你可以复制、修改、分发及商业使用本项目，但必须保留许可证与版权声明，并在修改文件时标明变更。项目按“现状”提供，不附带任何明示或默示保证。
