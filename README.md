# Xu Lab Journal Club

站点地址：[https://jc.xulab.science](https://jc.xulab.science)

本仓库用于徐振江实验室（Xu Lab）文献汇报的**认领登记**与**汇报笔记提交**（Public 仓库，无需加入实验室 GitHub Team，有 GitHub 账号即可参与）。

## 参与流程

1. **认领文献**：前往 [https://jc.xulab.science](https://jc.xulab.science)，点击待读文献右侧的「认领汇报」提交 Issue。
2. **提交笔记**：阅读完成后，参考 [reports/_template.md](reports/_template.md) 模板，按固定格式 `reports/<汇报日期YYYY-MM-DD>-<第一作者姓>-<发表年份>-<期刊全称>/index.md` 创建文件并提交 **Pull Request**（例如 `reports/2026-12-21-prasoodanan-2026-nature-microbiology/index.md`，同一年同一第一作者同期刊有多篇时可加 `a`/`b` 后缀）：
   - 可直接在 GitHub 网页端打开 `reports/` 目录 → **Add file → Create new file**；
   - 图片可直接拖拽到 GitHub 网页编辑器中上传；
   - 填写完成后选择 **Create a new branch for this commit and start a pull request**。
3. **审核与发布**：导师/管理员审核 Merge 后，站点自动重新构建并发布至 `https://jc.xulab.science`。

---

## 运维与部署设置备忘

### 1. 架构与文件说明
- **站点地址**：`https://jc.xulab.science`（GitHub Pages 托管，与私有主站 `xu-research-lab/xu-research-lab.github.io` 独立；公开仓库无需将成员拉入 GitHub Team，有 GitHub 账号即可提 Issue / PR）
- **核心文件**：
  - [build_site.py](build_site.py) & [style.css](style.css)：静态站点生成器（依赖 `markdown`、`pyyaml`），拉取 Zotero 文献池并渲染 `reports/*/index.md`（支持 KaTeX LaTeX 公式与 Open Graph 微信分享标签），输出到 `_site/` 并自动生成 `_site/CNAME`（`jc.xulab.science`）
  - [reports/_template.md](reports/_template.md)：汇报笔记模板（必填 frontmatter：`title`、`date`、`presenter`、`paper_title`，以及 `paper_doi` 或 `citation_key` 二选一）
  - [.github/ISSUE_TEMPLATE/journal-club-claim.yml](.github/ISSUE_TEMPLATE/journal-club-claim.yml)：认领文献 Issue 表单
  - [.github/workflows/pr-check.yml](.github/workflows/pr-check.yml) + [.github/scripts/validate_journal_club.py](.github/scripts/validate_journal_club.py)：PR 自动校验必填 frontmatter、禁止本地绝对路径图片、检查相对路径图片是否存在
  - [.github/workflows/deploy.yml](.github/workflows/deploy.yml)：`main` 分支有提交、认领 Issue 变更（`opened`/`edited`/`closed`/`reopened`）、手动触发（`workflow_dispatch`）或每天北京时间 04:00（`cron: '0 20 * * *'`）自动同步 Zotero 与认领状态并部署 GitHub Pages

### 2. Zotero 同步与 `ZOTERO_API_KEY` 生成步骤
- **数据源**：Zotero Group `6186424`（`xu-research-lab`）下名为 `journal-club` 的 Collection（与 `Publications` 并列；也可用环境变量 `ZOTERO_JC_COLLECTION` 覆盖 Collection ID）。
- **去重规则**：`reports/*/index.md` 中已填写匹配 `paper_doi` 或 `citation_key` 的文献会自动从待认领池移除；认领状态由仓库内 `open` 状态的 GitHub Issue 自动同步。
- **如何生成并配置 `ZOTERO_API_KEY`**：
  1. 用有权限访问 `xu-research-lab` 群组的账号登录 `https://www.zotero.org/settings/keys/new`。
  2. **Key Description**：填写备注名（如 `journal-club-site`）。
  3. **Personal Library**：取消勾选（无需读取个人库）。
  4. **Default Group Permissions**：选 `None`，然后在下方 **Per Group Permissions** 中找到 `xu-research-lab`，设为 **Read Only**。
  5. 点击 **Save Key**，立即复制生成的密钥（Zotero 只显示这一次）。
  6. 打开仓库 `https://github.com/xu-research-lab/journal-club/settings/secrets/actions` → **New repository secret**：
     - **Name**：`ZOTERO_API_KEY`
     - **Secret**：粘贴刚才复制的密钥并保存。
- **本地调试**：在本地运行 Zotero 桌面端时，可执行 `python3 build_site.py --local`（需先安装 `pip install markdown pyyaml`）预览构建结果。

### 3. GitHub Pages 配置
- 打开 `https://github.com/xu-research-lab/journal-club/settings/pages`：
  - **Build and deployment → Source**：必须选择 **`GitHub Actions`**（未开启会导致部署报 404 `Ensure GitHub Pages has been enabled`）。
  - **Custom domain**：填入 `jc.xulab.science`，DNS 校验通过后点击 **Check again** 并勾选 **Enforce HTTPS**。

### 4. Cloudflare DNS 配置（`xulab.science`）
- 登录 Cloudflare Dashboard → `xulab.science` → **DNS → Records**，添加/确认：
  - **Type**：`CNAME`
  - **Name**：`jc`
  - **Target**：`xu-research-lab.github.io`（GitHub Pages 规定同组织下所有仓库的 CNAME Target 统一为 `<组织名>.github.io`，不能带 `/journal-club` 路径；GitHub 会根据请求 `Host` 自动路由到本仓库）
  - **Proxy status**：**`DNS only`（灰色云朵）** — 务必关闭橙色代理，否则 GitHub Pages DNS 校验会报 `InvalidDNSError` 且无法自动签发 HTTPS 证书。

