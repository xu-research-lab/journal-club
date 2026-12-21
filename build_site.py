#!/usr/bin/env python3
"""Build the standalone jc.xulab.science static site from Zotero + reports/."""
import glob
import html
import json
import os
import re
import shutil
import sys
import urllib.parse
import urllib.request

import markdown
import yaml

REPO = os.path.dirname(os.path.abspath(__file__))
SITE_URL = "https://jc.xulab.science"
GITHUB_REPO = "https://github.com/xu-research-lab/journal-club"
GITHUB_API_ISSUES = "https://api.github.com/repos/xu-research-lab/journal-club/issues?state=open&per_page=100"
LAB_SITE = "https://xulab.science"
GROUP = "groups/6186424"
BASE_WEB = f"https://api.zotero.org/{GROUP}"
BASE_LOCAL = f"http://127.0.0.1:23119/api/{GROUP}"
COLLECTION_NAME = "journal-club"
OUT_DIR = os.path.join(REPO, "_site")
REPORTS_DIR = os.path.join(REPO, "reports")

KATEX_HEAD = """<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body, {delimiters: [{left: '$$', right: '$$', display: true}, {left: '$', right: '$', display: false}]});"></script>"""


def zotero_get(url):
    headers = {
        "Zotero-API-Version": "3",
        "Zotero-API-Key": os.environ.get("ZOTERO_API_KEY", ""),
    }
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r), r.headers


def fetch_zotero_pool(local=False):
    base_api = BASE_LOCAL if local else BASE_WEB
    override = os.environ.get("ZOTERO_JC_COLLECTION", "").strip()
    try:
        col_key = override
        if not col_key:
            cols, _ = zotero_get(f"{base_api}/collections?limit=100")
            for c in cols:
                if c.get("data", {}).get("name", "").strip().lower() == COLLECTION_NAME:
                    col_key = c["key"]
                    break
        if not col_key:
            print("WARNING: Zotero collection 'journal-club' not found; skipping pool sync.")
            return []
        items, start = [], 0
        while True:
            url = f"{base_api}/collections/{col_key}/items?format=json&include=data&limit=100&start={start}"
            batch, headers = zotero_get(url)
            items += batch
            total = int(headers.get("Total-Results", 0))
            start += 100
            if start >= total:
                return items
    except Exception as e:
        print(f"WARNING: could not reach Zotero API ({e}); skipping pool sync.")
        return []


def fetch_claim_issues():
    """Fetch open journal-club claim issues from GitHub and index by DOI/key and title."""
    by_key, by_title = {}, {}
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "journal-club-builder"}
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        req = urllib.request.Request(GITHUB_API_ISSUES, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as r:
            issues = json.load(r)
    except Exception as e:
        print(f"WARNING: could not fetch GitHub claim issues ({e}); skipping.")
        return by_key, by_title

    for iss in issues:
        if "pull_request" in iss:
            continue
        body = iss.get("body") or ""
        fields = {}
        for m in re.finditer(r"^###\s+(.+?)\s*\n+([^\n#]+)", body, re.MULTILINE):
            fields[m.group(1).strip()] = m.group(2).strip()
        presenter = fields.get("汇报人") or iss.get("user", {}).get("login") or ""
        planned = fields.get("计划汇报日期", "")
        if planned == "_No response_":
            planned = ""
        info = {"presenter": presenter, "date": planned, "url": iss.get("html_url", "")}
        doi_or_key = re.sub(r"^https?://doi\.org/", "", fields.get("DOI / Citation Key", ""), flags=re.I).strip().lower()
        if doi_or_key and doi_or_key != "_no response_":
            by_key[doi_or_key] = info
        paper = re.sub(r"\s+", " ", fields.get("文献标题", "")).strip().lower()
        if paper and paper != "_no response_":
            by_title[paper] = info
    return by_key, by_title


def parse_report(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.DOTALL)
    if not m:
        return None
    fm = yaml.safe_load(m.group(1)) or {}
    body = m.group(2)
    slug = os.path.basename(os.path.dirname(path))
    return {"slug": slug, "dir": os.path.dirname(path), "fm": fm, "body": body}


def render_page(title, description, url_path, body_html, extra_head=""):
    full_url = f"{SITE_URL}{url_path}"
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(description)}">
  <meta property="og:url" content="{html.escape(full_url)}">
  <link rel="stylesheet" href="/style.css">
  {extra_head}
</head>
<body>
  <div class="container">
    <header class="site-header">
      <a class="site-title" href="/">Xu Lab Journal Club</a>
      <nav class="site-nav">
        <a href="/#reports">往期汇报</a>
        <a href="/#pool">待认领文献池</a>
        <a href="{GITHUB_REPO}" target="_blank" rel="noopener">GitHub</a>
      </nav>
    </header>
    {body_html}
  </div>
</body>
</html>
"""


def format_authors(creators):
    authors = [c for c in creators if c.get("creatorType", "author") == "author"] or creators
    names = [c.get("lastName") or c.get("name") or "" for c in authors[:2]]
    names = [n for n in names if n]
    if not names:
        return "Unknown"
    return ", ".join(names) + (" et al." if len(authors) > 2 else "")


def extract_year(date_str):
    m = re.search(r"\b(19|20)\d{2}\b", str(date_str or ""))
    return m.group(0) if m else ""


def build_pool_html(items, reported_dois, reported_cites, claim_by_key, claim_by_title):
    rows = []
    for it in items:
        data = it.get("data", {})
        if data.get("itemType") in ("attachment", "note", "annotation"):
            continue
        tags = [t.get("tag", "").strip() for t in data.get("tags", []) if t.get("tag", "").strip()]

        title = (data.get("title") or "Untitled").strip()
        doi = (data.get("DOI") or "").strip()
        url = (data.get("url") or "").strip()
        cite_key = (data.get("citationKey") or it.get("key") or "").strip()

        if (doi and doi.lower() in reported_dois) or (cite_key and cite_key.lower() in reported_cites):
            continue

        link = f"https://doi.org/{doi}" if doi else url
        title_html = f'<a href="{html.escape(link)}" target="_blank" rel="noopener">{html.escape(title)}</a>' if link else html.escape(title)
        authors = format_authors(data.get("creators", []))
        year = extract_year(data.get("date", ""))
        venue = data.get("publicationTitle") or data.get("proceedingsTitle") or data.get("bookTitle") or ""
        meta = " · ".join(html.escape(p) for p in (authors, venue, year) if p)

        tag_html = "".join(f'<span class="tag">{html.escape(t)}</span>' for t in tags[:4]) or "—"
        norm_title = re.sub(r"\s+", " ", title).strip().lower()
        issue_claim = (
            (doi and claim_by_key.get(doi.lower()))
            or (cite_key and claim_by_key.get(cite_key.lower()))
            or claim_by_title.get(norm_title)
        )
        if issue_claim:
            label = f"已认领：{issue_claim['presenter']}" + (f" ({issue_claim['date']})" if issue_claim["date"] else "")
            claim_cell = f'<a class="meta" href="{html.escape(issue_claim["url"])}" target="_blank" rel="noopener">{html.escape(label)}</a>'
        else:
            params = urllib.parse.urlencode({
                "template": "journal-club-claim.yml",
                "title": f"[Journal Club] {title[:80]}",
                "paper": title,
                "doi": doi or cite_key,
            })
            claim_url = f"{GITHUB_REPO}/issues/new?{params}"
            claim_cell = f'<a class="btn-claim" href="{html.escape(claim_url)}" target="_blank" rel="noopener">认领汇报</a>'

        rows.append(f"<tr><td>{title_html}</td><td>{meta}</td><td>{tag_html}</td><td>{claim_cell}</td></tr>")

    if not rows:
        return '<p class="meta">暂无待认领文献。</p>'

    return (
        '<div class="table-wrap"><table><thead><tr>'
        "<th>文献</th><th>作者 / 期刊 / 年份</th><th>标签</th><th>状态</th>"
        "</tr></thead><tbody>" + "\n".join(rows) + "</tbody></table></div>"
    )


def main():
    local = "--local" in sys.argv
    if os.path.exists(OUT_DIR):
        shutil.rmtree(OUT_DIR)
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copy2(os.path.join(REPO, "style.css"), os.path.join(OUT_DIR, "style.css"))
    with open(os.path.join(OUT_DIR, "CNAME"), "w", encoding="utf-8") as f:
        f.write("jc.xulab.science\n")

    reports = []
    for path in glob.glob(os.path.join(REPORTS_DIR, "*", "index.md")):
        rep = parse_report(path)
        if rep:
            reports.append(rep)
    reports.sort(key=lambda r: str(r["fm"].get("date", "")), reverse=True)

    reported_dois, reported_cites = set(), set()
    report_cards = []
    md = markdown.Markdown(extensions=["tables", "fenced_code", "nl2br"])

    for rep in reports:
        fm = rep["fm"]
        slug = rep["slug"]
        title = str(fm.get("title") or slug)
        date = str(fm.get("date") or "")
        presenter = str(fm.get("presenter") or "")
        paper_title = str(fm.get("paper_title") or "")
        paper_authors = str(fm.get("paper_authors") or "")
        paper_journal = str(fm.get("paper_journal") or "")
        paper_doi = str(fm.get("paper_doi") or "").strip()
        cite_key = str(fm.get("citation_key") or "").strip()
        tags = fm.get("tags") or []

        if paper_doi:
            reported_dois.add(paper_doi.lower())
        if cite_key:
            reported_cites.add(cite_key.lower())

        out_rep_dir = os.path.join(OUT_DIR, "reports", slug)
        shutil.copytree(rep["dir"], out_rep_dir)

        md.reset()
        content_html = md.convert(rep["body"])

        paper_lines = []
        if presenter:
            paper_lines.append(f"<strong>汇报人</strong>：{html.escape(presenter)} &nbsp;|&nbsp; <strong>日期</strong>：{html.escape(date)}")
        if paper_title:
            paper_lines.append(f"<strong>原文</strong>：{html.escape(paper_title)}")
        ref = " · ".join(p for p in (paper_authors, paper_journal) if p)
        if ref:
            paper_lines.append(f"<strong>出处</strong>：{html.escape(ref)}")
        if paper_doi:
            doi_url = f"https://doi.org/{paper_doi}"
            paper_lines.append(f'<strong>DOI</strong>：<a href="{html.escape(doi_url)}" target="_blank" rel="noopener">{html.escape(paper_doi)}</a>')

        tag_html = "".join(f'<span class="tag">{html.escape(str(t))}</span>' for t in tags)
        report_url = f"{SITE_URL}/reports/{slug}/"
        mail_href = "mailto:?" + urllib.parse.urlencode({"subject": title, "body": f"{title}\n{report_url}"})
        share_html = f"""
        <div class="share-bar">
          <span class="share-label">分享：</span>
          <button class="btn-share js-copy" type="button" title="复制链接（微信分享）" aria-label="复制链接（微信分享）" data-copy="{html.escape(report_url, quote=True)}">
            <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8.691 2.188C3.891 2.188 0 5.476 0 9.53c0 2.212 1.17 4.203 3.002 5.55a.59.59 0 0 1 .213.665l-.39 1.48c-.019.07-.048.141-.048.213 0 .163.13.295.29.295a.326.326 0 0 0 .167-.054l1.903-1.114a.864.864 0 0 1 .717-.098 10.16 10.16 0 0 0 2.837.403c.276 0 .543-.027.811-.05-.857-2.578.157-4.972 1.932-6.446 1.703-1.415 3.882-1.98 5.853-1.838-.576-3.583-4.196-6.348-8.596-6.348zM5.785 5.991c.642 0 1.162.529 1.162 1.18a1.17 1.17 0 0 1-1.162 1.178A1.17 1.17 0 0 1 4.623 7.17c0-.651.52-1.18 1.162-1.18zm5.813 0c.642 0 1.162.529 1.162 1.18a1.17 1.17 0 0 1-1.162 1.178 1.17 1.17 0 0 1-1.162-1.178c0-.651.52-1.18 1.162-1.18zm5.34 2.867c-1.797-.052-3.746.512-5.28 1.786-1.72 1.428-2.687 3.72-1.78 6.22.942 2.453 3.666 4.229 6.884 4.229.826 0 1.622-.12 2.361-.336a.722.722 0 0 1 .598.082l1.584.926a.272.272 0 0 0 .14.047c.134 0 .24-.111.24-.247 0-.06-.023-.12-.038-.177l-.327-1.233a.582.582 0 0 1-.023-.156.49.49 0 0 1 .201-.398C23.024 18.48 24 16.82 24 14.98c0-3.21-2.931-5.837-7.062-6.122zm-2.17 2.82c.535 0 .969.44.969.982a.976.976 0 0 1-.969.983.976.976 0 0 1-.969-.983c0-.542.434-.982.97-.982zm4.844 0c.535 0 .969.44.969.982a.976.976 0 0 1-.969.983.976.976 0 0 1-.969-.983c0-.542.434-.982.969-.982z"/></svg>
          </button>
          <button class="btn-share js-copy" type="button" title="复制标题与链接" aria-label="复制标题与链接" data-copy="{html.escape(title + chr(10) + report_url, quote=True)}">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
          </button>
          <a class="btn-share" href="{html.escape(mail_href, quote=True)}" title="邮件分享" aria-label="邮件分享">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg>
          </a>
          <button class="btn-share" type="button" id="native-share" style="display:none" title="更多分享" aria-label="更多分享" data-title="{html.escape(title, quote=True)}" data-url="{html.escape(report_url, quote=True)}">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" y1="13.51" x2="15.42" y2="17.49"/><line x1="15.41" y1="6.51" x2="8.59" y2="10.49"/></svg>
          </button>
          <span class="share-status" id="share-status" aria-live="polite"></span>
        </div>
        <script>
          (function() {{
            var statusEl = document.getElementById('share-status');
            function showCopied() {{
              statusEl.textContent = '已复制，可粘贴分享';
              setTimeout(function() {{ statusEl.textContent = ''; }}, 2000);
            }}
            function fallbackCopy(text) {{
              var ta = document.createElement('textarea');
              ta.value = text;
              ta.setAttribute('readonly', '');
              ta.style.position = 'fixed';
              ta.style.opacity = '0';
              document.body.appendChild(ta);
              ta.focus();
              ta.select();
              ta.setSelectionRange(0, text.length);
              var ok = false;
              try {{ ok = document.execCommand('copy'); }} catch (e) {{}}
              document.body.removeChild(ta);
              if (ok) showCopied();
              else window.prompt('请复制以下内容：', text);
            }}
            document.querySelectorAll('.js-copy').forEach(function(btn) {{
              btn.addEventListener('click', function() {{
                var text = btn.getAttribute('data-copy');
                if (navigator.clipboard && navigator.clipboard.writeText) {{
                  navigator.clipboard.writeText(text).then(showCopied).catch(function() {{ fallbackCopy(text); }});
                }} else {{
                  fallbackCopy(text);
                }}
              }});
            }});
            var nativeBtn = document.getElementById('native-share');
            if (navigator.share && nativeBtn) {{
              nativeBtn.style.display = 'inline-flex';
              nativeBtn.addEventListener('click', function() {{
                navigator.share({{ title: nativeBtn.getAttribute('data-title'), url: nativeBtn.getAttribute('data-url') }});
              }});
            }}
          }})();
        </script>
        """
        article_html = (
            f'<p><a href="/">← 返回列表</a></p>'
            f"<h1>{html.escape(title)}</h1>"
            f'<div class="paper-box">{"<br>".join(paper_lines)}'
            + (f'<div style="margin-top:0.4rem">{tag_html}</div>' if tag_html else "")
            + "</div>"
            f'<article class="report-body">{content_html}</article>'
            + share_html
        )
        desc = f"{presenter} 汇报：{paper_title or title}"
        page_html = render_page(title, desc, f"/reports/{slug}/", article_html, KATEX_HEAD)
        with open(os.path.join(out_rep_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(page_html)

        card_meta = " · ".join(html.escape(p) for p in (presenter, date, paper_journal) if p)
        report_cards.append(
            f'<div class="report-card">'
            f'<h3><a href="/reports/{html.escape(slug)}/">{html.escape(title)}</a></h3>'
            f'<div class="meta">{card_meta}</div>'
            + (f'<div class="meta" style="margin-top:0.25rem">{html.escape(paper_title)}</div>' if paper_title else "")
            + (f'<div style="margin-top:0.4rem">{tag_html}</div>' if tag_html else "")
            + "</div>"
        )

    items = fetch_zotero_pool(local=local)
    claim_by_key, claim_by_title = fetch_claim_issues()
    pool_html = build_pool_html(items, reported_dois, reported_cites, claim_by_key, claim_by_title)
    reports_html = '<div class="report-list">' + "\n".join(report_cards) + "</div>" if report_cards else '<p class="meta">暂无已发布汇报。</p>'

    index_body = f"""
    <section class="steps">
      <strong>参与流程</strong>
      <ol>
        <li>在下方待认领文献池点击「认领汇报」，提交 GitHub Issue 登记汇报人与计划日期。</li>
        <li>读完后参考 <a href="{GITHUB_REPO}/blob/main/reports/_template.md" target="_blank" rel="noopener">reports/_template.md</a>，按 <code>reports/&lt;汇报日期YYYY-MM-DD&gt;-&lt;第一作者姓&gt;-&lt;发表年份&gt;-&lt;期刊全称&gt;/index.md</code>（如 <code>reports/2026-12-21-prasoodanan-2026-nature-microbiology/index.md</code>）提交 Pull Request。</li>
        <li>审核 Merge 后自动发布到本站点，直接复制文章链接分享到微信即可。</li>
      </ol>
    </section>

    <h2 id="reports">往期汇报</h2>
    {reports_html}

    <h2 id="pool">待认领文献池</h2>
    {pool_html}
    """

    index_html = render_page(
        "Xu Lab Journal Club",
        "徐振江实验室 Journal Club 文献池与汇报笔记",
        "/",
        index_body,
    )
    with open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_html)
    print(f"Built site: {len(reports)} report(s), {len(items)} Zotero item(s) -> {OUT_DIR}")


if __name__ == "__main__":
    main()
