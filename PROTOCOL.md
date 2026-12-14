# Edge benchmark measurement contracts

Fixed after full503linepaper reading, full381linebenchmark.py and290lineAXscript review,131lineREADME review, and full two-sheet workbook inspection. This is an artifact-informed protocol, not an outcome-blind preregistration. It does not reproduce hardware or model inference and will not relabel author results as newly measured results.

## Sources

Cloud to Edge, arXiv2604.24785v2 (3August2026), Renney,Trad,Mattarock,Evetts,Wood. Author-linked repository pinned bd2c60a5da1515612696d8a8e878dca6df2d5df7, Apache2.0. OSF5r9t4 benchmark_results.xlsx, SHA256 fa1b599c089e61461cdbb757a4e0fa77a31590cd6df6cdcea20888ffcf17d5c4. Preserve original source bytes and workbook formulas/caches privately. Never run a real network/model endpoint for the offline experiment. Original workbook/PDF are not publicly redistributed.

## Artifact review

All46benchmark rows are retained, including allpower modes, model identifiers and missing/ambiguous fields. Recompute requested-cap throughput H/J, energy per token M*J/H (numericallyMJ/Mtok), volume conversion cm3to m3, and density using cached reportedK and E; compare with cached workbook fields without editing the original. Use source header avg_ttft_s as seconds for the source-data view, while retaining the paper's millisecond label as an unresolved paper/artifact unit discrepancy. Do not convert a published figure silently. Report source token field20for41rows and200for5rows against paper text100without claiming which schedule generated each printed table number. Do not reconcile different model aliases without explicit mapping; preserve qwen2/qwen2.5 distinction. All rows are mean summaries, not reconstructed per-run replicates; no fabricated confidence intervals, throughput correction or energy traces.

## Primary controlled experiment

Extract the three original CPU/GPU/Hailo benchmark function ASTs without imports/main and execute with explicitly injected mockrequests, fakeclock, JSON and silentprint. No original HTTP client or modelservice used. For each function evaluate caps20/100/200, actualcompletionfractions1/4,1/2,1, elapsed1/2/4seconds, and with/withoutan initial nonempty transport chunk carrying emptycontent:162fixtures. A final mocked event carries eval_count equal actualcompletioncount; currentfunctionsignorethatfield. Clockvalues are deterministic. Scripted actualcompletioncount is fixturetruth, not tokens measured from generatedtext. Actualsourceoutputis elapsed/TTFT/text; the source’s downstream reporting numerator remains requestedcap. Compare cap/elapsed with fixtureactual/elapsed. Source overstatement ratio is cap/actual, not an estimate of actualauthorrunbias. No onlineattack/credentialdata.

Separately compare timeof firstnonemptycontent with timeoffirstnonblanktransportline. In with-emptycontent fixtures Hailo clocks the earlier transportline, whereas CPU/GPU waitforcontent. Report bothdefinitions; do not assume a universalTTFTdefinition or source hardware outcome. The AXpath is statically reviewed only: its prefill boundary differs, and this experiment doesnotclaimruntimecoverageofAX.

## Checks and application

Independent checker recomputes all162fixtureexpectedvalues, sourcecodehashes and rationalmetricidentities. Preserve firstoutputs before fresh deterministicreproduction. Unitconversionfixtures must include0.5seconds→500ms and1J/token→1MJ/Mtok. Invalidinput/zeroactualcount must yield explicitundefined, not zeroeffort. No suppression of disagreement.

Application: source-bound46-row metricreview withactualsourceunitsandpower-modefilters, requested-vs-actualtoken counterexample, throughput/energytradeoffplot, prospective measurementreceipt showing which fields need actualcounts, andlocalreviewnotes/exports. Any edited token/powerassumption is a hypothetical scenario and must not overwrite source rows. No hardwaredeployment, correct-inference-qualityguarantee, currentpriceadvice ornewpaperbenchmarkclaim. Nooutreach.
