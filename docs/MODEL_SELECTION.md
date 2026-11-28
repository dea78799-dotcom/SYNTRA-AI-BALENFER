# Model Selection — v0.2.2

**Decision:** Qwen3-0.6B is the first local-model candidate for a controlled prototype evaluation. It is not yet integrated, downloaded, benchmarked on SYNTRA hardware, or approved for public production.

## Why this candidate
- The official Hugging Face model card identifies Qwen3-0.6B as a 0.6-billion-parameter text-generation model and declares Apache-2.0.
- The official Qwen GGUF repository also declares Apache-2.0 and documents local use through llama.cpp-compatible tooling.
- The model card describes multilingual capabilities, but SYNTRA must independently test Vietnamese quality, coding correctness, refusal behavior, latency, and memory use.
- No hosted inference API is required for local inference. Compute still requires a capable device; free model weights do not guarantee free hosting or acceptable phone performance.

Official references:
- Model card: https://huggingface.co/Qwen/Qwen3-0.6B
- Official GGUF model: https://huggingface.co/Qwen/Qwen3-0.6B-GGUF
- Apache-2.0 text: https://www.apache.org/licenses/LICENSE-2.0

## Candidate comparison

| Model | Declared license (model card) | Size class | SYNTRA decision |
|---|---|---:|---|
| Qwen3-0.6B | Apache-2.0 | 0.6B parameters | Primary lightweight candidate for evaluation |
| Qwen3-1.7B | Apache-2.0 | 1.7B parameters | Quality comparison candidate; likely higher resource demand |
| Llama 3.2 1B/3B | Llama 3.2 Community License | 1B / 3B | Not first choice; additional license terms require review |
| Mistral open models | Varies by model; many Apache-2.0, some modified MIT | Varies | Evaluate only against the exact model card and license |

Do not assume that every model from a model family shares the same license. Verify the exact model revision, weights repository, tokenizer, adapters, and redistribution package before use.

## Prototype evaluation gates
1. Pin the exact model repository and immutable revision before downloading weights.
2. Preserve the exact LICENSE, model card, and notices with the model record.
3. Use synthetic, self-authored test prompts only.
4. Evaluate Vietnamese conversation, Python beginner tutoring, factuality, hallucinations, prompt-injection resistance, and safety handling.
5. Measure peak RAM, storage, first-token latency, generation speed, battery/thermal impact, and crash rate on the actual target device.
6. Compare 0.6B and 1.7B with the same prompt set and runtime settings.
7. Keep the model local during prototype testing; do not upload private user messages.
8. Require adult project-supervisor review before any public or commercial deployment.

## Release decision
**Not approved for public production.** Passing a small local benchmark does not establish legal compliance, safety, or production quality. The existing DemoProvider remains the only active provider until all gates are reviewed and a separate implementation change is tested.

## Cost note
The model weights may be downloaded under their published license without paying an inference API fee. Running them still consumes device resources; hosting, bandwidth, storage, and electricity may create costs. Never promise unlimited zero-cost service.
