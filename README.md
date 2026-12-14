# Measure Twice

[Interactive metric-review site](https://harsh23kashyap.github.io/measure-twice-edge/)

A source-bound measurement audit following Renney, Trad, Mattarock, Evetts and Wood, *Cloud to Edge: Benchmarking LLM Inference On Hardware-Accelerated Single-Board Computers*, [arXiv2604.24785v2](https://arxiv.org/abs/2604.24785v2).

## Reproduce

Use Python3.12+ and Node24:

```sh
python -m pip install -r requirements.txt
python verify_release.py
node check_browser_math.mjs
node --check site/app.mjs
python -m http.server 8000 --directory site
```

The verifier acquires five public source files into a temporary directory, checks their fixed hashes, runs the source audit and162 offline fixtures, then compares the fresh output with the saved result. No real HTTP inference client, model, GPU or hardware endpoint is used. The only source-function calls run inside injected mock requests and deterministic clocks.

Browser arithmetic is checked against all162fixtures and46source records, explicit time conversions and2907scenario boundaries. Zero actual output gives undefined energy per token and overstatement ratio. Invalid elapsed time prevents a scenario receipt.

## Result and interpretation

The requested-cap numerator differs from an actual-output numerator when a scripted response ends early. Quarter/half/full-cap fixtures imply4×/2×/1×rates. The Hailo path clocks a transport event before content in empty-content fixtures. These are controlled counterexamples, not measured bias in the authors' hardware results.

All46source workbook rows are preserved as factual derived records. Energy, density and volume calculations reconcile. Workbook units/token fields differ from the paper's descriptions; those discrepancies remain visible instead of silently correcting published figures. No per-run uncertainty, inference quality or new hardware benchmark is claimed. See PROTOCOL.md and FINDINGS.md.

## Sources and rights

- [Original source repository](https://github.com/kaze-technologies/LLM-Edge-Benchmarking-Suite/tree/bd2c60a5da1515612696d8a8e878dca6df2d5df7), pinned tobd2c60a5da1515612696d8a8e878dca6df2d5df7. Original code is Apache2.0; acquisition retains its unchanged license. This project does not relicense it.
- [OSF workbook](https://osf.io/5r9t4/), SHA256fa1b599c089e61461cdbb757a4e0fa77a31590cd6df6cdcea20888ffcf17d5c4.
- Original workbook and paper are not bundled. Derived source rows retain original row IDs, model strings, modes and units. MIT applies to authored code and documentation only.

## Interface scope

Device/record filters, unit conversion, source warnings, hypothetical counts/power/time, finite timeline, saved local notes and receipts. No telemetry or model calls. Desktop and390pxphone controls, zero/missing inputs, note persistence, actual downloads and404recovery checked. Spoken screen reader, OS-level reduced motion,200%zoom, exhaustive contrast and user study remain incomplete. Performance scores require a successful measured report and are not assumed.
