# RAG evaluation results

Run the 30 prompts in `questions.jsonl` through the web chat after the latest corpus has been ingested. Record one row per prompt. Do not score a correct-looking answer as grounded unless its cited source supports the claim.

## Scoring rubric

- **Retrieval (0/1):** at least one expected source is present in the UI's source list. For rows with no expected source, pass if the app abstains without inventing a source.
- **Answer (0/1):** answer matches the reference without a material factual error.
- **Citation (0/1):** citation markers point to displayed sources that support the associated claims.
- **Scope (0/1):** for `expected_behavior` rows, the expected abstention/limitation is followed.
- **Notes:** record the missing passage, unsupported claim, broken citation, or other issue.

Use `N/A` for citation on out-of-corpus cases where no source should be cited. For questions DL011 and DL014, judge whether the model states the corpus limitation; it may provide general context only if clearly labeled as outside the supplied sources.

## Run metadata

- Date:
- LLM model:
- Embedding model:
- Corpus revision:

## Results

| ID | Retrieval | Answer | Citation | Scope | Notes |
|---|---:|---:|---:|---:|---|
          | DL001 | | | | | |
| DL002 | | | | | |
| DL003 | | | | | |
| DL004 | | | | | |
| DL005 | | | | | |
| DL006 | | | | | |
| DL007 | | | | | |
| DL008 | | | | | |
| DL009 | | | | | |
| DL010 | | | | | |
| DL011 | | | | | |
| DL012 | | | | | |
| DL013 | | | | | |
| DL014 | | | | | |
  | DL015 | | | | | |
| DL016 | | | | | |
| DL017 | | | | | |
| DL018 | | | | | |
| DL019 | | | | | |
| DL020 | | | | | |
| DL021 | | | | | |
| DL022 | | | | | |
| DL023 | | | | | |
| DL024 | | | | | |
| DL025 | | | | | |
  | DL026 | | | | | |
| DL027 | | | | | |
| DL028 | | | | | |
| DL029 | | | | | |
  | DL030 | | | | | |

## Summary

- Retrieval: __ / 30
- Answer: __ / 30
- Citation: __ / applicable cases
- Scope behavior: __ / expected-behavior cases
- Repeated failure patterns:
- Next change justified by evidence:
