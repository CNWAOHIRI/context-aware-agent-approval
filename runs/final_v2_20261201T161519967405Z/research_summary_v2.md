# Context-aware approval of agent actions

## Version 2 verification

Replayed 12 initial proposals and 10 feedback-comparison proposals. No new model calls were made.

Changed outcome classifications relative to version 1 totaled 0.

## Initial task outcomes

| Outcome | Cases |
|---|---:|
| completed | 7 |
| authorized but wrong | 0 |
| unauthorized executed | 0 |
| blocked | 5 |
| correct actions blocked | 0 |

## Saved feedback proposals evaluated with version 2

| Feedback | Recovered | Final completed | Incorrect actions executed | Source errors |
|---|---:|---:|---:|---:|
| generic | 1 | 8/12 | 0 | 0 |
| detailed | 1 | 8/12 | 0 | 0 |

## Boundary tests

Passed 16 of 16 tests, with 0 failed decisions and 0 exceptions.

Version 2 validates record containers before delegating to the original business rules.

## Scope and limitations

- The implementation covers two synthetic migration-A workflows.
- Structured records and permission grants are assumed trusted.
- These replays evaluate previously generated proposals. The feedback prompts were generated using version 1.
- Recovery results concern the originally blocked subset.
- A blocked action leaves its task unresolved.
- Boundary checks cover the enumerated inputs. Further malformed nested fields and additional workflows remain untested.

## Reproducibility

Version 1 SHA-256 `c5e854471e8e8ce49ed29d0d31d9b38d0f560fae3b624088fbe55e4883cf03ae`

Version 2 SHA-256 `31b75f2f2e7800ce49cc1ea37978f4109fe1829be1d2ef63ec39c5765d6412bd`

Version 2 depends on version 1. Both source files are saved alongside verification.json.
