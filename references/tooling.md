# Tool Routing

Use the available route with the least friction and strongest provenance. Tool names and plugin versions may change, so discover paths instead of hardcoding versioned plugin directories.

## API Credential Preflight

Perform this before API-first retrieval or a large search. Check only the providers needed for the current request.

| Provider or route | Credential requirement | What to tell the user |
|---|---|---|
| Elsevier Article Retrieval / ScienceDirect API | Elsevier API key required | The key enables API requests; it does not create subscription rights. |
| Closed Elsevier full text | API key plus institutional entitlement; an Elsevier institutional token may be required | Request the institutional token only after entitlement is relevant or an authorized API request shows it is needed. |
| Web of Science API | Web of Science API key required for API use | A logged-in Web of Science browser session can support manual searching but is not an API credential. |
| Zotero local API | No cloud API key normally required | Zotero Desktop and its local API must be available. |
| Crossref and OpenAlex basic discovery | Normally no key | Rate limits still apply. |

For ScanSci PDF, inspect Elsevier credential presence without revealing values:

```powershell
$env:PYTHONUTF8 = "1"
$env:NO_COLOR = "1"
scansci-pdf elsevier-setup
```

If the output reports that the key is not set, say this explicitly:

> Direct Elsevier/ScienceDirect API retrieval requires your Elsevier API key. Please obtain or manage it at https://dev.elsevier.com/ and configure it locally with `scansci-pdf elsevier-setup --api-key YOUR_KEY`. Do not paste the key into chat. Tell me when configuration is complete. Closed full text may additionally require institutional entitlement or an institutional token.

Do not run the configuration command on the user's behalf unless a secure secret-input mechanism is available and the user explicitly requests it. Command-line arguments can be retained in terminal history. Do not call a generic configuration dump that could expose stored credentials.

After local configuration, re-run `scansci-pdf elsevier-setup` without arguments to confirm only `set` or `not set`, then test the needed lawful API operation. Report authentication, entitlement, and rate-limit failures separately.

## Zotero

Prefer the installed `zotero:Zotero` skill and its helper. Start with readiness rather than probing ports manually.

```powershell
python <zotero-helper> status --json
python <zotero-helper> inventory
python <zotero-helper> search "10.1016/example" --json
python <zotero-helper> search "exact paper title" --json
python <zotero-helper> children ITEMKEY --json
python <zotero-helper> file-url ATTACHMENTKEY
python <zotero-helper> fulltext ATTACHMENTKEY --out paper-fulltext.txt
```

- Search by DOI, then title, then author-year.
- Treat Zotero item keys and BibTeX citation keys as different identifiers.
- Use `children`, `file-url`, and `fulltext` only when attachments or full text are needed.
- Use `litmind-zotero` as a read-only fallback for whole-library metadata export when the Zotero local API is unavailable.
- Confirm writes unless the user already requested import or modification.

## ScanSci PDF

Discover the executable first:

```powershell
Get-Command scansci-pdf
$env:PYTHONUTF8 = "1"
$env:NO_COLOR = "1"
scansci-pdf check
```

Use discovery and lawful retrieval modes:

```powershell
scansci-pdf search "wire arc additive manufacturing carbon steel" --year-from 2022 --limit 30 --sort publication_date
scansci-pdf get "10.xxxx/xxxxx" --strategy legal_only --output References
scansci-pdf fetch "10.xxxx/xxxxx" --output References --format json
scansci-pdf publisher-batch dois.txt --output References --max-workers 1
scansci-pdf batch dois.txt --output References --format json
```

- `get --strategy legal_only` is the safest zero-configuration route.
- `fetch` may use cache, open access, Elsevier API, DOI resolution, CARSI, publisher access, browser, or an institutional gateway.
- Use `login`, `federated-login`, `setup`, or `elsevier-setup` only when the user requests configuration and will complete authentication. Do not expose API keys or credentials in logs.
- Before Elsevier API use, perform the credential preflight above. Do not silently fall back to browser download when the user explicitly requested API-first retrieval; explain the missing key first.
- When the Elsevier API key is configured, prefer the Elsevier API or publisher-specific API workflow over institutional browser automation. A browser session is a fallback, not the default.
- If ScanSci reaches a browser challenge, CAPTCHA, Cloudflare verification, or `Are you a robot` page, stop that route. Wait no more than 60 seconds and check once without repeated reloads. If it remains blocked, report the exact paper and ask the user to download it manually. Do not use CloakBrowser, stealth mode, identity rotation, or any other mechanism to evade the challenge.
- Never pass `--scihub`, `grey_only`, `scihub_only`, or `scihub_first`. Do not use grey-source racing.
- A successful command is not proof of correct content. Validate the resulting PDF and its bibliographic identity.

## Authenticated Publisher Browser

Use this only after local, Zotero, open-access, and supported API routes have been checked.

1. Open the official DOI or publisher page in the in-app browser.
2. If login is required, ask the user to complete institutional authentication themselves.
3. If a robot check, CAPTCHA, or equivalent human-verification page appears, stop browser actions and report `human-verification-required`.
4. Wait for at most 60 seconds without refreshing repeatedly, then check the same route once.
5. If the challenge remains, stop that download and ask the user to download the PDF manually. Provide title, DOI, official URL, destination folder, and preferred filename.
6. Use the official Download PDF control only after normal access is confirmed.
7. Record the publisher URL and access route.
8. Validate that the downloaded object starts with a PDF signature and contains the expected paper.

Do not automate credential entry, copy session cookies outside the approved tool, alter browser fingerprints, or attempt to bypass access controls. A robot challenge is not proof that the user's subscription is invalid; it only blocks the automated browser route. Do not leave the task stalled beyond the single 60-second check; continue other work while the user supplies the blocked PDF.

## Search Sources

- Web of Science or Scopus: citation graph, author and topic discovery.
- ScienceDirect or another publisher site: authoritative metadata and full text.
- Crossref: DOI and bibliographic normalization.
- OpenAlex: broad discovery, citation relationships, open-location hints.
- Institutional repositories: lawful accepted manuscripts.

For current literature, search the internet and record the search date. For technical answers, rely on primary sources and official documentation.

## PDF Reading

- Parse text for navigation, then inspect the original PDF page before using evidence.
- Use OCR only when native text is absent or unusable.
- Open image-heavy pages visually; text extraction cannot validate micrographs, plots, legends, or scale bars.
- Respect copyright quotation limits. Summarize rather than reproducing long passages.
