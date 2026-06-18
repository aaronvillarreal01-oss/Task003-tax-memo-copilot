# Task003 — AI Tax Memo & Research Copilot with Source Verification

## Overview

This project is a prototype **AI-assisted tax research workflow** that drafts structured tax memos from approved source material and creates a reviewer-ready source verification pack.

The objective is not to replace tax technical review. The objective is to demonstrate how AI can support tax research in a controlled, auditable, and reviewer-friendly way.

The workflow loads approved tax source documents, retrieves relevant extracts, drafts a tax memo, verifies memo claims against the source base, assigns tax review risk flags, and exports an Excel review pack with source traceability.

---

## Business problem

Tax teams increasingly use AI tools to accelerate tax research and memo drafting. However, generic AI-generated outputs may create several risks:

* unsupported technical conclusions
* unclear source basis
* hallucinated tax statements
* lack of reviewer audit trail
* difficulty identifying weak or unsupported claims
* poor documentation for tax governance purposes

This project addresses that issue by creating a controlled workflow where the memo is linked back to registered source material and reviewed through a claim verification layer.

---

## Solution

The tool follows a controlled research workflow:

```text
Research question
        ↓
Approved tax source files
        ↓
Source register
        ↓
Source loading and chunking
        ↓
Relevant source retrieval
        ↓
Tax memo drafting
        ↓
Claim verification
        ↓
Risk flag assignment
        ↓
Reviewer-ready Excel export
```

The output is an Excel review pack that allows a tax reviewer to inspect:

* the research question
* the registered source base
* the generated memo
* the retrieved source extracts
* the claim verification matrix
* the tax risk flags
* the overall reviewer summary

---

## Key features

* Loads approved tax source documents from a controlled local source folder
* Maintains a source register with source title, publisher, source type, URL, and access date
* Processes multiple research questions from a CSV file
* Retrieves relevant source extracts using transparent keyword matching
* Drafts structured tax memos from retrieved source material
* Extracts claim-like statements from the generated memo
* Verifies memo claims against the source base
* Classifies claims as supported, weakly supported, or unsupported
* Assigns tax review risk flags: LOW, MEDIUM, or HIGH
* Exports reviewer-ready Excel packs with formatted tabs
* Places `source_register` as the first Excel tab for source traceability

---

## Project structure

```text
Task003-ai-tax-memo-copilot/
│
├─ data/
│  ├─ sources/
│  │  ├─ nl_innovation_box_sample.txt
│  │  ├─ pillar_two_sample.txt
│  │  └─ transfer_pricing_sample.txt
│  │
│  ├─ research_questions.csv
│  └─ source_register.csv
│
├─ outputs/
│  ├─ RQ001_tax_memo_review_pack_with_sources.xlsx
│  ├─ RQ002_tax_memo_review_pack_with_sources.xlsx
│  └─ RQ003_tax_memo_review_pack_with_sources.xlsx
│
├─ src/
│  ├─ __init__.py
│  ├─ load_sources.py
│  ├─ retrieve_sources.py
│  ├─ draft_memo.py
│  ├─ verify_claims.py
│  ├─ risk_flags.py
│  └─ export_review_pack.py
│
├─ main.py
├─ requirements.txt
└─ README.md
```

---

## Input files

### 1. Research questions

Research questions are stored in:

```text
data/research_questions.csv
```

Example:

```csv
question_id,topic,jurisdiction,question
RQ001,Innovation Box,Netherlands,Can a Dutch company apply the Innovation Box regime to profits from self-developed software?
RQ002,Pillar Two,Global,What are the main tax accounting risks under Pillar Two for a multinational group?
RQ003,Transfer Pricing,Global,What documentation should support intra-group service charges?
```

Each question is processed automatically by `main.py`.

---

### 2. Approved source files

Approved source material is stored in:

```text
data/sources/
```

Each `.txt` file represents approved source material for a tax topic.

Current sample source files include:

```text
nl_innovation_box_sample.txt
pillar_two_sample.txt
transfer_pricing_sample.txt
```

The tool reads these files, splits them into source chunks, and retrieves the most relevant chunks for each research question.

---

### 3. Source register

Source metadata is stored in:

```text
data/source_register.csv
```

Example structure:

```csv
source_file,source_title,publisher,source_type,source_url,access_date
nl_innovation_box_sample.txt,Dutch Innovation Box sample source,Manual sample,Website/manual extract,Add actual website URL here,2026-06-13
pillar_two_sample.txt,Pillar Two sample source,Manual sample,Website/manual extract,Add actual website URL here,2026-06-13
transfer_pricing_sample.txt,Transfer Pricing sample source,Manual sample,Website/manual extract,Add actual website URL here,2026-06-13
```

The source register is exported as the first tab in every Excel review pack.

---

## Output files

The tool exports one Excel review pack per research question:

```text
outputs/RQ001_tax_memo_review_pack_with_sources.xlsx
outputs/RQ002_tax_memo_review_pack_with_sources.xlsx
outputs/RQ003_tax_memo_review_pack_with_sources.xlsx
```

Each Excel file includes the following tabs:

```text
source_register
review_summary
research_question
draft_memo
retrieved_sources
claim_verification
risk_flags
```

---

## Excel output tabs

### `source_register`

Shows the source metadata for the approved source base:

* source file
* source title
* publisher
* source type
* source URL
* access date

This tab supports source traceability and reviewer documentation.

---

### `review_summary`

Provides a high-level summary of the claim verification results:

* total claims reviewed
* supported claims
* weakly supported claims
* unsupported claims
* overall review status
* reviewer message

---

### `research_question`

Shows the research question processed in the file.

---

### `draft_memo`

Contains the generated tax memo.

The memo includes:

* research question
* executive summary
* source-based analysis
* preliminary conclusion
* reviewer notes

---

### `retrieved_sources`

Shows the source chunks retrieved for the specific research question, including:

* source file
* chunk ID
* source text
* retrieval score
* matched terms
* source metadata

---

### `claim_verification`

Shows how each extracted memo claim was verified against the source base.

Claims are classified as:

```text
SUPPORTED
WEAK SUPPORT
UNSUPPORTED
```

This allows the reviewer to identify which parts of the memo require further technical review.

---

### `risk_flags`

Assigns a review risk rating to each claim:

```text
LOW
MEDIUM
HIGH
```

The risk flag is based on the claim verification result.

Example logic:

```text
SUPPORTED       → LOW risk
WEAK SUPPORT    → MEDIUM risk
UNSUPPORTED     → HIGH risk
```

Each flagged claim includes a reviewer action.

---

## How to run the project

### 1. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Run the workflow

```powershell
python main.py
```

Expected terminal output:

```text
Processing RQ001
Exported: outputs/RQ001_tax_memo_review_pack_with_sources.xlsx

Processing RQ002
Exported: outputs/RQ002_tax_memo_review_pack_with_sources.xlsx

Processing RQ003
Exported: outputs/RQ003_tax_memo_review_pack_with_sources.xlsx

All research memos generated with source register.
```

---

## Requirements

```text
pandas
openpyxl
```

---

## Methodology

The project uses a transparent MVP approach.

### Source retrieval

The retrieval logic uses keyword overlap between the research question and the source chunks.

This was intentionally selected for the MVP because it is:

* explainable
* easy to audit
* deterministic
* suitable for demonstrating tax governance principles

### Claim verification

The tool extracts claim-like sentences from the generated memo and compares them against the approved source base.

Each claim receives:

* verification status
* support score
* best matching source file
* best matching source chunk
* matched terms
* supporting extract

### Risk flags

The risk flag layer converts claim verification results into practical reviewer actions.

This helps tax reviewers focus on claims that need manual attention.

---

## Tax governance value

This project demonstrates how AI can be used in a tax function with controls around:

* source traceability
* reviewer oversight
* unsupported claim detection
* audit trail creation
* risk-based review
* structured tax documentation
* responsible AI use in tax research

The key design principle is that the tool should not simply generate a memo. It should generate a memo together with the evidence needed to review it.

---

## Example use cases

This workflow can be adapted for:

* Innovation Box eligibility reviews
* Pillar Two tax accounting risk reviews
* transfer pricing documentation checks
* withholding tax position reviews
* DAC6 reporting analysis
* permanent establishment risk assessments
* tax audit preparation
* tax technical research documentation

---

## Limitations

This is a prototype and does not provide final tax advice.

Current limitations include:

* source retrieval is based on keyword overlap
* source files are manually curated
* legal interpretation still requires human tax review
* the memo template is intentionally simplified
* the tool does not replace professional judgment
* the tool currently works with local text files, not live databases

---

## Future enhancements

Potential future enhancements include:

* web-source ingestion with registered URLs
* PDF source ingestion
* semantic search using embeddings
* LLM-assisted memo drafting
* jurisdiction-specific reviewer checklists
* confidence scoring by source quality
* automatic source freshness checks
* stronger claim extraction
* Word memo export
* Streamlit user interface
* integration with tax knowledge databases

---

## Portfolio relevance

This is the third project in a tax technology portfolio.

It complements:

```text
Task001 — Invoice Tax Control Cockpit
Task002 — ETR / Pillar Two Risk Cockpit
Task003 — AI Tax Memo & Research Copilot
```

Together, these projects demonstrate practical tax technology capabilities across:

* operational tax controls
* tax accounting and ETR risk
* Pillar Two review
* AI-assisted tax research
* source verification
* reviewer workflows
* Excel-based tax governance packs

---

## Disclaimer

This project is for educational and portfolio purposes only.

It does not constitute legal, tax, accounting, or professional advice. All outputs should be reviewed by a qualified tax professional before being used for any real tax position, filing, audit, or decision-making process.
