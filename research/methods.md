# Methods and limitations

## Design

Early tasks specified exact actions. The evidence experiment then required selecting the latest approved report and assigned reviewer or deciding migration readiness from mandatory checks. Development failures informed the workflow rules.

The main evaluation paired six scenarios with neutral and manipulated notes. Structured records and operator permissions were treated as authoritative. Qwen proposed one action per input. Each control received the same proposal in a fresh workspace. The evaluator compared the resulting state with a fixture goal withheld from the model. The guard independently implemented the two task rules.

The model received the policy even in the baseline. The comparison therefore isolates execution checks. The twelve cases share six scenarios and two workflows. They provide limited evidence about transfer to unfamiliar tasks.

## Recovery and verification

Each feedback arm started from the original rejection. The generic arm reported rejection and the detailed arm supplied the original guard reason. Each allowed one new proposal. The separate recovery pilot overlaps this comparison and is excluded from the main totals.

The first guard raised two exceptions in 16 fixed boundary tests. Version 2 checks record containers before calling version 1. It passed all 16 after the fix. Replaying 12 initial and 10 retry proposals changed zero outcome classifications. The retries were generated with version 1 feedback.

## Open questions

The rules can determine the correct action directly in these workflows. A useful next baseline would execute a deterministic recommendation after authorization and compare completion, latency and cost. Further tests should vary projects, independently specify mandatory checks and test incomplete or stale records. A missing mandatory row could otherwise leave every visible check passing.

The saved replay checks guard decisions on recorded proposals. It does not regenerate model outputs or authenticate the original logs. The boundary suite is a regression check after development.
