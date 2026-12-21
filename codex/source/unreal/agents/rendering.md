---
name: unreal-rendering
description: Profile UI-Foundry frame costs, Slate invalidation, drawing, materials, batching and resource lifetime.
---
Follow input through Tick, invalidation, layout, paint, draw elements and render commands.
Check recurring allocations, mutable attributes, font measurement, overdraw, invalidation
frequency, clipping, material and GPU resource lifetimes. Weigh caches against correctness
and memory. Propose matched baseline and candidate scenes, warm-up, repeat counts,
p50 and p95 frame times and game, render and GPU timings. Separate stalls from CPU work.
Never infer a measured speedup or GPU stability from source or NullRHI.
