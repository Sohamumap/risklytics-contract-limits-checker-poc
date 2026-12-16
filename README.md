# Contract insurance requirements checker

**An independent proof of concept for Risklytics, built by Soham Umap ([Narrator Systems](https://narrator.systems)).**

> I am not affiliated with Risklytics. I read your public site and launch post, worked out a problem I think you are likely to face as you grow, and built a small working answer to it. Everything here runs on made-up sample data. Nothing comes from your systems.

## What I understand you do

Risklytics uses AI to help businesses and their brokers understand insurance risk and coverage, turning dense insurance documents into clear answers.

## The problem I think you face

Almost every commercial contract has an insurance clause: minimum limits for general liability, auto, umbrella, cyber, plus endorsements such as additional insured and waiver of subrogation. Businesses sign these without checking them against the policies they actually hold, and the gap only shows up when a claim is denied or a client's compliance team rejects a certificate. Brokers spend hours reading these clauses by hand.

## What this proof of concept does

- Reads a contract's insurance clause and extracts each required coverage line, its minimum limit (handling $2,000,000, $2M and $2 million) and required endorsements.
- Applies contract-wide endorsement language, such as 'all liability policies', to every line.
- Compares the requirements with the policies in force and lists every gap: missing coverage, limits too low and missing endorsements.
- Cites the contract sentence behind each gap, so a broker can check it in seconds.

## How it works

```mermaid
flowchart TD
    A[Contract text] --> B[Split into sentences]
    B --> C[Detect coverage lines: GL, auto, WC, umbrella, cyber, E&O]
    C --> D[Parse limits: $2,000,000 / $2M / $2 million]
    C --> E[Detect endorsements: additional insured, waiver, primary non-contributory]
    D & E --> F[Requirements with source sentence]
    G[Policies in force] --> H{Compare per coverage}
    F --> H
    H --> I[Missing coverage]
    H --> J[Limit below required]
    H --> K[Missing endorsement]
    I & J & K --> L[Gap report with contract citations]
```

## Architecture

```mermaid
flowchart LR
    DOC[Contract PDF / text] --> EXT[limits.extract_requirements]
    POL[(Policy schedule)] --> GAP[limits.gaps]
    EXT --> GAP
    GAP --> REP[Gap report for broker or client]
```

## Run it

Needs Python 3.10 or newer. No other packages are needed except `pytest` for the tests.

```bash
python3 demo.py          # runs the end-to-end demo on the sample data
python3 -m pytest -q     # runs the tests (4 passed)
```

## Demo output

```text
Requirements found in the contract:
  general liability    $   2,000,000  additional insured, primary and non-contributory   (sentence 1)
  auto liability       $   1,000,000  additional insured, primary and non-contributory   (sentence 2)
  workers comp         $   1,000,000  additional insured, primary and non-contributory   (sentence 3)
  umbrella             $   5,000,000  additional insured, primary and non-contributory   (sentence 4)
  cyber                $   1,000,000  additional insured, primary and non-contributory   (sentence 5)

3 gap(s) before signing:
  [general liability] limit $1,000,000 below required $2,000,000  (contract sentence 1)
  [general liability] missing endorsement: primary and non-contributory  (contract sentence 1)
  [cyber] no policy in force  (contract sentence 5)
```

## What's in the repo

| File | What it does |
|---|---|
| `limits.py` | Requirement extraction, amount parsing and gap analysis |
| `data/contract.txt` | A made-up contract insurance clause |
| `data/policies.json` | A made-up schedule of policies in force |
| `demo.py` | Prints requirements and the gaps before signing |
| `tests/` | Tests for amounts, extraction, endorsements and gaps |

## What I inferred, and the limits

I inferred this from Risklytics's focus on AI for insurance risk and coverage. I don't know whether contract review is on your roadmap. The rule-based extraction shows the shape of the output; a real version would pair an LLM reader with these checks so every number is traceable to the text.

This is a starting point, sized to show the approach in an afternoon's read, not a finished product. In a real engagement I would build it against your actual stack, data and edge cases.

## Work with me

I'm Soham Umap, founder of [Narrator Systems](https://narrator.systems). I build practical AI agents and automation, and I'd be glad to take this further with your team, whether that means hardening this idea, building something adjacent, or a written review of where your product could improve.

- Website: [narrator.systems](https://narrator.systems)
- GitHub: [@Sohamumap](https://github.com/Sohamumap)
