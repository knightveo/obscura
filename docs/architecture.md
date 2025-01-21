# Obscura architecture

The pipeline is intentionally decomposed:

`ingest -> normalize -> encode -> fuse -> evaluate`

Each stage has an explicit input/output boundary so preprocessing changes can be
replayed independently of model/runtime changes. Evaluation artifacts include the
configuration and input snapshot used to produce them.