# Evidence Records

Use UTF-8 CSV or a structured table. Keep candidate screening, downloads, and claim evidence separate so an abstract-only record cannot accidentally appear fully verified.

## Literature Inventory

Recommended fields:

```text
record_id
doi_normalized
title
authors
year
journal
volume_issue_pages_or_article_number
publisher_url
discovery_source
discovery_query
in_existing_bibliography
in_zotero
zotero_item_key
local_pdf_path
access_status
read_status
notes
```

`access_status`: `local`, `zotero`, `open-access`, `publisher-api`, `institutional-browser`, or `unavailable`.

`read_status`: `metadata-only`, `abstract-read`, `full-text-read`, or `relevant-passage-verified`.

## Download Log

Recommended fields:

```text
doi_normalized
title
requested_source
access_route
download_url
download_date
output_filename
bytes
page_count
pdf_valid
bibliographic_identity_verified
duplicate_of
error
```

## Claim-Evidence Matrix

Recommended fields:

```text
claim_id
manuscript_location
claim_text
source_record_id
exact_locator
evidence_type
authors_observation
authors_interpretation
transfer_or_inference
applicability
limitations
supports_or_conflicts
verification_status
reviewer_notes
```

`evidence_type`: `direct`, `analogous`, `contextual`, or `conflicting`.

Use separate rows when multiple sources support one claim or one source supports multiple distinct claims.

## Full-Text Availability Report

For inaccessible candidates, record the DOI, authoritative metadata URL, routes attempted, last attempt date, and the consequence for the manuscript. Do not fabricate a summary from snippets.

## Review Synthesis

Organize the narrative by question or mechanism rather than paper-by-paper chronology. For each theme:

1. State the convergent finding.
2. Compare materials and methods.
3. Identify conflicts and explain likely condition differences.
4. State the evidence gap.
5. Relate the evidence to the current manuscript without overstating transferability.
