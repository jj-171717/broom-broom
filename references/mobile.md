# Set a budget the phone can disprove

These are **unverified trial presets**, selected to expose bottlenecks in a six-car slice. No device performance is implied. Assign a URP asset per quality level, start with Forward, baked lighting, opaque road, no motion blur, no per-frame cubemap renders. Keep input, collision, lamp cues and HUD resolution identical.

| Initial ceiling or setting | Low | Medium | High |
|---|---:|---:|---:|
| Target on 60 Hz panel | 30 fps | 30 fps | 60 fps |
| Frame interval / working CPU and GPU target each | 33.33 / 26 ms | 33.33 / 26 ms | 16.67 / 13 ms |
| Render scale / MSAA | .70 / off | .85 / 2× | 1 / 2× |
| Hero / near rival / distant rival, k triangles | 24 / 8 / 2 | 45 / 15 / 4 | 70 / 24 / 6 |
| Visible scene k triangles / camera draws | 180 / 120 | 320 / 200 | 500 / 300 |
| Hero map edge / resident texture trial cap | 1K / 96 MiB | 2K / 160 MiB | 2K / 256 MiB |
| Main shadow / distance | contact patches only | 1024 / 25 m | 2048 / 45 m |
| Rain particle cap / bloom | 64 / off | 180 / low | 320 / selective bright cores |
| Probe / car finish | baked / Lit | baked / Lit | baked blend / test coat |

**Reasoning.** Leave about 20% headroom per overlapping processor for spikes, scheduling and heat. Measure critical path separately. At medium five near rivals plus hero leave 200k visible triangles for streets. A 2K ASTC 6×6 map with full mips costs roughly 342² × 16 × 4/3 ≈ 2.38 MiB on supporting hardware. Include lightmaps, shadow maps, render targets, UI, mesh buffers, decompression fallback and scene overlap separately in peak memory. A .70 scale shades about 49% of native pixels before MSAA and fixed costs. These estimates guide experiments. Replace the table with measured limits in the project.

## Diagnose one variable at a time

1. Record build hash, phone, SoC, OS, API, refresh rate, quality, actual resolution, ambient conditions, battery, brightness and charging state. Use [mobile frame-rate rules](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/Application-targetFrameRate.html) and choose a supported refresh divisor. Check Android optimized frame pacing and iOS refresh settings. A cap cannot guarantee cadence.
2. Seed one route and traffic pattern. After warmup repeat garage swap → crowded launch → wet tunnel → finish → retry for 15 minutes on a minimum Android, minimum iPhone and faster representative. Include background and resume. Record early and final 3 minutes separately. Repeat three times per change at comparable starting temperature.
3. Attach [Unity Profiler](https://docs.unity3d.com/6000.0/Documentation/Manual/profiler-profiling-applications.html) to development players without deep profiling for diagnosis. Inspect render thread, main thread, GPU where available, allocation spikes and Frame Debugger passes. Use Android GPU Inspector or Xcode Instruments/Metal for supported traces. Recheck presentation timing, thermal state and energy in release builds.
4. Sort actual presented intervals, record p50/p95/p99, >1.5× interval count and longest hitch. Trial gate ≤1% above 1.5× and no repeated stalls over 100 ms. Log peak resident memory, GC bytes/frame, battery drain/hour at fixed brightness and end thermal state. Compare paired runs. Keep a setting only if the hot window passes and the same camera preserves cues.
5. GPU bound? Halve shaded area as a diagnostic, then disable overdraw, extra lights/shadows and post individually. CPU bound? Pool spray and traffic with hard caps, stream road cells ahead and cull behind. Use LODGroup screen heights (try .35/.12), check transition popping, avoid double rendering crossfades on low. Bake occlusion only where large blockers help. Compare SRP Batcher compatible variants to instancing repeated identical props using actual draw events. Strip unused variants after testing all quality paths.
6. Memory peak? Release garage-only assets after handoff, avoid Read/Write copies, stream mips and retest ten retries. On sustained pressure step down spray, shadows, render scale, then cadence at a safe boundary. Use hysteresis, e.g. 5 s overloaded and 60 s cool before recovery. React immediately to severe platform thermal warnings. Avoid rebuilding pipelines in a corner. Offer a battery saver and cap idle menus.

Record one row per run. Leave missing metrics blank.

```csv
build,device,OS,API,Hz,tier,route,window,resolution,CPUms,GPUms,p50,p95,p99,latePct,maxMs,peakMiB,GCbytes,thermal,batteryPctHour,capture,decision
```
