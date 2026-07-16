---
name: retrieve-and-verify-literature
description: Search scholarly literature, perform an explicit API-credential preflight, deduplicate against project files and Zotero, legally retrieve open-access or institutionally entitled PDFs, read full text and figures, verify manuscript claims with page-level evidence, and export auditable reference records. Use when Codex is asked to find recent or related papers, download PDFs, inspect closed-access articles through an authenticated institutional session, review Zotero collections or attachments, build a literature review, verify citations, or prevent unsupported and hallucinated references.
---

# Retrieve and Verify Literature

Build a traceable chain from discovery to full text to claim-level evidence. Prefer existing local and Zotero material before downloading anything.

## Nonnegotiable Rules

- Use abstracts and search snippets for screening only. Do not use them as proof of detailed mechanisms, numerical values, or causal claims.
- Mark each source as `metadata-only`, `abstract-read`, `full-text-read`, or `relevant-passage-verified`.
- Support manuscript claims only with full text that was actually opened and checked. Record a page, section, figure, table, or supplementary locator.
- Distinguish the authors' observation, the authors' interpretation, and the current analysis or transfer inference.
- Use only legal access routes: local files, Zotero attachments, open access, official publisher APIs, institutional subscriptions, or a browser session authenticated by the user.
- For online full-text retrieval, prefer an official publisher API over browser-mediated institutional access whenever the API supports the publisher and the required key is configured. Do not open the browser first merely because a logged-in session exists.
- Never use Sci-Hub, grey-source modes, credential bypasses, CAPTCHA circumvention, or copied credentials. Never ask the user to disclose a password; let the user complete interactive login.
- Treat `Are you a robot`, CAPTCHA, Cloudflare challenge, and equivalent human-verification pages as a hard automation boundary. Stop browser actions, wait no more than 60 seconds, and check once. If the challenge remains, report the blocked paper immediately and ask the user to download it manually. Do not loop retries, rotate identities, alter fingerprints, or use stealth tooling to evade the challenge.
- Before using an API-backed route, run a non-secret credential preflight. If a required key is missing, explicitly name the provider, credential, purpose, local configuration method, and available fallback instead of silently degrading or waiting for a failed download.
- Never ask the user to paste a complete API key or institutional token into chat. Ask them to configure it locally, never echo it, and never write it into a project file or report.
- Do not claim that OpenAI or the agent has a publisher subscription. Attribute access to the user's entitlement or an open source.
- Do not modify Zotero or import records unless the user explicitly asks for that write action.

## Workflow

### 1. Establish Scope

1. Identify the manuscript, topic, date range, material or population, methods, target claims, and desired deliverables.
2. Locate the project's reference folder and bibliography. Preserve the user's folder organization.
3. Extract existing DOI, title, author-year, standard, and software references before searching.

### 2. Run Access and API Preflight

1. Identify which requested sources and operations require credentials. Do not demand unrelated keys.
2. Check credential presence with a status command that does not reveal secret values.
3. For Elsevier or ScienceDirect API retrieval, check `scansci-pdf elsevier-setup` with no key arguments.
4. If the Elsevier API key is absent, explicitly ask the user to configure an **Elsevier API key** locally. Explain that it enables Article Retrieval API access but does not itself grant subscription entitlement.
5. Request an **Elsevier institutional token** separately only when subscribed full text requires it and the user or institution has one.
6. For Web of Science or another database API, name that provider's key separately. A logged-in browser session is not the same as an API key.
7. If the user declines or cannot provide a key, state which API route is unavailable and continue with local, Zotero, open-access, or authenticated-browser routes only when those satisfy the request.

Use this request pattern:

> To use [provider/API] for [operation], I need [exact credential]. Please configure it locally using [method] and tell me when it is ready; do not paste the secret into chat. Without it, I can still use [fallback], but [specific limitation] will remain.

### 3. Inventory Existing Literature

1. Search project PDFs and Zotero before online retrieval.
2. Query Zotero by normalized DOI first, exact title second, and author-year keywords third.
3. Inspect child attachments and indexed full text only when the task requires PDFs or content.
4. Build a deduplicated inventory keyed by normalized DOI; use normalized title plus year when DOI is absent.
5. Prefer the publisher version of record, but retain a lawful accepted manuscript when it is the only readable full text.

Read [references/tooling.md](references/tooling.md) when operating Zotero, ScanSci PDF, publisher APIs, or authenticated browsers.

### 4. Discover Candidates

1. Derive concept blocks from the manuscript: material, process, exposure, measurement, mechanism, and model.
2. Search exact phrases and controlled variants. Use backward citations, forward citations, related-article links, and recurring authors.
3. Use Web of Science or Scopus for citation relationships when available; use Crossref and OpenAlex for metadata checks; use publisher sites for the authoritative record.
4. For technical claims, prefer original research, standards, official documentation, and primary publisher pages.
5. Log the query, database, search date, candidate count, and inclusion or exclusion reason.

### 5. Resolve and Acquire Full Text

Use this order:

1. Existing project PDF.
2. Zotero attachment.
3. Open-access publisher copy or institutional repository.
4. Official publisher API with the user's configured key and entitlement; prefer this over any authenticated-browser download.
5. `scansci-pdf` in legal-only or institutional mode, ensuring its API route is attempted before publisher-browser automation when supported.
6. Official publisher page in the user's authenticated browser session.
7. Mark unavailable and stop treating the paper as claim-level evidence.

Prefer API and local-file routes so work can continue while the screen is locked. Use interactive browser control only after API routes are unavailable, unsupported, or insufficient. If the browser presents a robot or CAPTCHA challenge, stop automation, wait up to 60 seconds without repeated refreshing, and perform one check. If it persists, hand the download to the user instead of leaving the task waiting.

For a manual-download handoff, provide the paper title, DOI, official publisher URL, requested destination folder, and preferred filename. Continue with other papers that do not depend on the blocked download, and mark the affected evidence as pending until the user supplies the PDF.

### 6. Validate and Archive PDFs

1. Confirm the file is a real PDF rather than an HTML login, denial, or error page.
2. Check page count, title, authors, DOI, article type, and whether the file is supplementary material.
3. Detect duplicate binaries and duplicate DOI records.
4. Rename valid PDFs to a filesystem-safe version of the full article title unless the user specifies another convention.
5. Save files only in the requested project reference folder and keep a download log.
6. Run `scripts/audit_pdfs.py` after a download batch. Treat its checks as necessary but not sufficient; manually confirm bibliographic identity.

### 7. Read the Evidence

1. Parse the full text and inspect the original pages containing relevant passages.
2. Inspect figures, tables, captions, equations, and supplementary material when the claim depends on them.
3. Use OCR for scanned PDFs, then manually verify numbers, symbols, units, subscripts, and transformation temperatures.
4. Record experimental conditions that control transferability: composition, process, heat treatment, heating and cooling rate, hold time, geometry, orientation, test method, and uncertainty.
5. For analogous materials, state why transfer is plausible and what limits it. Do not silently convert evidence from another alloy or process into a direct fact.

### 8. Build Claim-Level Evidence

For every proposed citation, record:

- claim supported;
- exact locator;
- evidence type: direct, analogous, conflicting, or contextual;
- authors' result and interpretation;
- applicability and limitations;
- recommended manuscript location;
- verification status.

Read [references/evidence-records.md](references/evidence-records.md) when producing an evidence matrix, literature review, or citation audit.

### 9. Deliver

Provide the highest-value artifacts required by the request:

- deduplicated literature inventory;
- downloaded PDF folder and download log;
- evidence matrix with exact locators;
- concise comparison of methods, findings, conflicts, and limitations;
- RIS or BibTeX records when requested;
- unavailable-full-text list;
- explicit list of claims that remain unsupported.

## Completion Gates

Before reporting completion, verify that:

- every cited record exists and its metadata matches the authoritative source;
- every substantive claim has a readable source and exact locator;
- every downloaded file passes PDF validation and bibliographic identity checks;
- duplicate records and duplicate PDFs are identified;
- inaccessible papers are not presented as if they were read;
- required API credentials were checked and any missing requirement was explicitly communicated;
- no complete key or token was exposed in chat, commands shown in reports, logs, or project files;
- any robot or CAPTCHA challenge was checked only once after a maximum 60-second wait, then reported for manual download rather than bypassed or left hanging;
- Zotero writes occurred only when requested;
- no prohibited acquisition route was used.
