# Verification checklist

## Setup and traceability

- [ ] Library version recorded, and matches the version the script ran with.
- [ ] Process filter recorded, with the rule used.
- [ ] Every parameter recorded: scale settings, degree, iterations, tolerance, early stopping.
- [ ] Small-dataset warning present when the group has fewer than 4 readings.
- [ ] Data size recorded for the filtered group and for the full file.

## Protocol

- [ ] Agreement tolerance set before the comparison, and recorded with a time or step order.
- [ ] Test set held back before any modelling choice.
- [ ] Test set scored once, after every choice was final.
- [ ] No setting tuned on the test set.
- [ ] No reading removed without a recorded user decision.
- [ ] Follow-up questions from the analyst review are answered, or listed as open.

## Numbers

- [ ] Every number in the report appears in the script output.
- [ ] Numbers are reported to the precision the data supports.
- [ ] Re-computed key numbers match, for groups of 500 or more readings: three to five numbers from the raw data.

## Scale parameters and verdicts

- [ ] Each verdict states the scale parameter that produced it.
- [ ] Local scale S_local lies in the practical range, 0.1 to 2. Any value outside is flagged.
- [ ] The primary analysis uses `S='auto'`. Fixed scale values appear only as optional zoom views, when the user asks for them, and each zoom states its scale. `varS=True` is used only with `S='auto'`.
- [ ] Groups with fewer than 4 readings are analysed with a warning that the results may not be reliable, in the chat and in the report.
- [ ] Global scale S_global is quoted with EGDF or QGDF only.
- [ ] The homogeneity verdict agrees with the number of peaks in the density.
- [ ] The scedasticity verdict agrees with the scale parameter's behaviour across the range.

## Figures

- [ ] Scedasticity plot appears only when the verdict is heteroscedastic.
- [ ] Density plot and the unusual readings appear, each with a reading guide.
- [ ] Library plots keep the library's default style.
- [ ] Each plot's caption matches the numbers in the report.

## Models

- [ ] Regressor weights come from `model.weights` and are reported with all rounds.
- [ ] Classifier weights are not taken from `model.weights`. If the library does not store them, the report says they are unavailable and gives the reason.
- [ ] Test-set scores are the ones reported, never training-set scores.

## Report content

- [ ] The scope note appears as the last section.
- [ ] The small-dataset warning appears when the group has fewer than 4 readings.
- [ ] Each unusual reading that changes a verdict has its own highlighted block with the reason.
- [ ] The plain-language summary matches the verdict.

## Verdict

- **Release:** every check passes.
- **Fix:** one or more failures that can be corrected in the report or script.
- **Hold:** a failure that needs a decision from the user, such as a missing protocol item or an unanswered question.
