# obscura

Research-oriented multimodal perception runtime and evaluation harness. The project keeps deterministic preprocessing, execution, feature extraction/fusion, and evaluation separate so experiments can be repeated without quietly changing the runtime path.

## Pipeline

ingest -> normalize -> encode -> fuse -> evaluate

The emphasis is on reproducibility, measurable data movement, and explicit boundaries between research code and runtime code.
