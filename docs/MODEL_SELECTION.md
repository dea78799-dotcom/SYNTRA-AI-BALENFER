# Model Selection — v0.2.3

**Decision:** Qwen3-0.6B remains the first local-model candidate for a controlled prototype evaluation. It is not integrated, downloaded, benchmarked on SYNTRA hardware, or approved for public production.

## Why this candidate
- The official Hugging Face model card identifies Qwen3-0.6B as a 0.6-billion-parameter text-generation model and declares Apache-2.0.
- The ggml-org GGUF repository provides a Q4_0 quantized build listed at approximately 429 MB.
- The model card describes multilingual capabilities, but SYNTRA must independently test Vietnamese quality, coding correctness, refusal behavior, latency, and memory use.
- No hosted inference API is required for local inference. Compute still requires a capable device; free model weights do not guarantee free hosting or acceptable phone performance.

Official references:
- Model card: https://huggingface.co/Qwen/Qwen3-0.6B
- GGUF model: https://huggingface.co/ggml-org/Qwen3-0.6B-GGUF
- Android runtime documentation: https://github.com/ggml-org/llama.cpp/blob/master/docs/android.md
- Apache-2.0 text: https://www.apache.org/licenses/LICENSE-2.0

## Target device: vivo Y04
Official vivo Vietnam specifications list the T7225 chipset, Android 14 / Funtouch OS 14, and RAM/storage variants of 4 GB + 64 GB, 4 GB + 128 GB, or 6 GB + 128 GB. The user's exact configuration has not yet been confirmed.

The Q4_0 model file is listed at approximately 429 MB. This is only the on-disk weight-file size, not the total memory needed while running. Android, runtime allocations, context/KV cache, and other apps need additional memory.

See [Android Device Evaluation](ANDROID_DEVICE_EVALUATION.md) and [device profile](android_device_profile.json).

## Candidate comparison
| Model | Declared license (model card) | Size class | SYNTRA decision |
|---|---|---:|---|
| Qwen3-0.6B | Apache-2.0 | 0.6B parameters | Primary lightweight candidate for evaluation |
| Qwen3-1.7B | Apache-2.0 | 1.7B parameters | Quality comparison candidate; likely higher resource demand |
| Llama 3.2 1B/3B | Llama 3.2 Community License | 1B / 3B | Not first choice; additional license terms require review |
| Mistral open models | Varies by model; many Apache-2.0, some modified MIT | Varies | Evaluate only against the exact model card and license |

Do not assume that every model from a model family shares the same license. Verify the exact model revision, weights repository, tokenizer, adapters, and redistribution package before use.

## Prototype evaluation gates
1. Confirm exact phone RAM/storage variant and available internal storage before any download.
2. Pin the exact model repository and immutable revision before downloading weights.
3. Preserve the exact LICENSE, model card, and notices with the model record.
4. Use synthetic, self-authored test prompts only.
5. Evaluate Vietnamese conversation, Python beginner tutoring, factuality, hallucinations, prompt-injection resistance, and safety handling.
6. Start with a small context (about 1024 tokens) and increase only if stable.
7. Measure peak RAM, storage, first-token latency, generation speed, battery/thermal impact, and crash rate on the actual target device.
8. Keep the model local during prototype testing; do not upload private user messages.
9. Require adult project-supervisor review before any public or commercial deployment.

## Release decision
**Not approved for public production.** Passing a small local benchmark does not establish legal compliance, safety, or production quality. The existing DemoProvider remains the only active provider until all gates are reviewed and a separate implementation change is tested.

## Cost note
The model weights may be downloaded under their published license without paying an inference API fee. Running them still consumes device resources; hosting, bandwidth, storage, and electricity may create costs. Never promise unlimited zero-cost service.
