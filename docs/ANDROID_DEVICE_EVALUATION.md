# Android Device Evaluation — Vivo Y04

**Target device:** vivo Y04, Android 14 / Funtouch OS 14  
**Status:** compatibility planning only; no model has been downloaded or run on the user's phone.

## Verified manufacturer specifications
The official vivo Vietnam specification page lists:
- SoC: T7225, 8 CPU cores, up to 1.8 GHz
- Android 14 / Funtouch OS 14
- RAM/storage configurations: 4 GB + 64 GB, 4 GB + 128 GB, or 6 GB + 128 GB
- Battery: 5,500 mAh

Source: https://www.vivo.com/vn/products/param/y04?id=9565

The exact RAM/storage configuration of the user's handset is not yet known. Do not infer it from the product name.

## Runtime path
The upstream llama.cpp project documents Android support, an Android Studio sample under `examples/llama.android`, and a Termux route. It warns that context size affects memory use and that memory spikes can terminate the process.

Source: https://github.com/ggml-org/llama.cpp/blob/master/docs/android.md

For SYNTRA's later native Android client, prefer evaluating the upstream Android sample/API before creating a custom Kotlin integration. Do not compile large native projects on the phone as the first step; that workflow is better done on a development computer or CI runner.

## Candidate model file
The ggml-org Qwen3-0.6B GGUF repository lists a Q4_0 quantized file at approximately 429 MB. This is model-file size only, not total runtime memory. Context/KV cache, runtime, Android, and other apps require additional memory.

Source: https://huggingface.co/ggml-org/Qwen3-0.6B-GGUF

## Conservative test plan
1. Confirm the phone's exact RAM/storage variant in Settings > About phone (or device information).
2. Check available internal storage. Do not download weights until there is comfortable free space beyond the model file size.
3. Record free RAM with normal apps closed; do not use memory expansion/virtual RAM as proof of physical RAM capacity.
4. Only if the device has sufficient free storage and memory, perform a short, supervised local test with a small context (start around 1024 tokens, then 2048 only if stable).
5. Record load success, peak memory if measurable, first-token latency, tokens/second, crash/restart, temperature, and battery impact.
6. Stop if the phone becomes unusually hot, unstable, or repeatedly closes the app. Do not leave long generation tests running unattended.
7. Compare Vietnamese answers and beginner Python tutoring with a fixed set of self-authored prompts. A successful load does not establish answer quality or safety.

## Initial decision
- Keep Qwen3-0.6B as a research candidate only.
- Keep the current backend DemoProvider as the active provider.
- Do not download the model or change the Android app yet.
- Do not promise that the Vivo Y04 can run it smoothly; the exact RAM variant and actual benchmark are unknown.
- If the phone is a 4 GB RAM variant, treat local inference as experimental and potentially constrained. If it is 6 GB, still benchmark before deciding.
- Do not install unofficial APKs or grant unnecessary permissions for this evaluation.

## Required user/device information
Before any model download, confirm:
- RAM: 4 GB or 6 GB
- Storage: 64 GB or 128 GB
- Free internal storage (approximate)

This information is used only to decide whether a cautious test is reasonable.
