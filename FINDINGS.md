# What an edge benchmark needs to count

Artifact-informed audit following Renney,Trad,Mattarock,EvettsandWood, arXiv2604.24785v2. No hardware inference, model downloads or new energy measurements were performed.

## Original evidence retained

All46mean-summary rows from the OSF workbook were retained and reconciled. Energy, reported-throughput density and volume conversions match the cached spreadsheet values within declared tolerances. The token field is20in41rows and200in5M5Stackrows. The paper describes100tokens. The workbook labels TTFTinseconds while the paper table labelsmilliseconds. Runtime code also labelsseconds. These are source/version/definition discrepancies to investigate, not grounds to silently rewrite published figures. No per-run detail files were present in the one-file OSF listing acquired here. No confidence interval or population conclusion is reconstructed from five-run means.

## Controlled code behaviour

Pinned original CPU,GPUandHailo benchmark function bodies were run with injected fakeclocksandmockrequests only.162fixtures span threecaps, threeactualcompletionfractions, threedurationsandtwoinitialchunkpatterns. Sourcefunctionresults are preserved. The source’s cap-based downstream numerator was compared with the scripted actualcount, which also appears as eval_countin the final mockevent.

All54quarter-cap fixtures imply4times the actual-count throughput; all54half-cap fixtures imply2times; all54full-cap fixtures agree. This is an arithmetic consequence under scripted earlycompletion, not evidence that originalhardwareproducedthosecounts. We cannot correct originalthroughput orenergy without retained actualcounts.

In27Hailofixtures with an initial nonemptytransportlinecarryingemptycontent, the sourceTTFTis0.1seconds while firstnonemptycontentarrivesat0.3seconds. CPUandGPUwaitfornonemptyresponsecontent. The27count is an authoredfixturecount, not prevalenceofhardwarebuffering. AXruntimecoveragewasnotexecuted; its sourceexplicitlytimesgenerationafterprefill, a differenttimingboundary.

## Validation and limits

Independent checks use rationalcounter/energyidentitiesandall162expectedfixtureoutcomes. Fresh outputmatchesfirstbytes. Upstreamcode is hash-boundandunchanged; its imports/mainandrealrequests are neverrun. A software counterexample establishes possibility, not real-world incidence. Power samples, actualoutputcounts, taskquality, thermal/coldstartbehaviour and run-levelvariance remain necessary before deployment comparisons. Modelnamealiases and the row34llama1Bname/3Bparameterfield are retained as supplied, not automatically merged or repaired. The expected application is a source-datareviewandprospectivemeasurementreceipt, not a new benchmark result.
