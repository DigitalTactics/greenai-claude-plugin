# Serving efficiency: batching, precision, speculative decoding, idle hardware

Read this when the code serves a self-hosted model, or when reviewing serving configuration (inference server
flags, Kubernetes manifests, notebook and dev GPU set-up). The rule throughout: turn on the optimised paths, test
quality on your own evaluation set, and keep a change only if measured energy per request falls at your real batch
sizes, not just latency.

## Order of work

- **Smallest model that meets the bar.** Confirm this before tuning the server
  ([cut the energy of serving a model](https://greenai.guide/how-do-i/cut-the-energy-of-serving-a-model/)).
- **An inference engine with continuous batching.** An accelerator serving one request at a time is underused but
  still drawing power. Kwon and colleagues reported that vLLM, with paged key-value cache management, gave 2 to 4
  times the throughput of earlier systems at the same latency
  ([cut the energy of serving a model](https://greenai.guide/how-do-i/cut-the-energy-of-serving-a-model/)).
- **Half precision or a tested quantised build** (below).
- **Optimised code paths:** efficient attention kernels (SDPA, FlashAttention), a static KV cache with compilation
  where the library supports it. These are often available but off by default. Warm up compiled models before
  measuring.
- **Runtime and hardware chosen on evidence:** benchmark two or three runtimes and GPU types at real batch sizes
  rather than using whatever trained the model. See [cpu-vs-gpu.md](cpu-vs-gpu.md).
- **Scale down or to zero when traffic is low** (below).
- **Cap output length and cache identical requests** at the application layer.

## Quantisation

Fewer bits per weight means less memory, often fewer or smaller GPUs, and often less energy per answer.

- Check for a ready-quantised release first (GGUF for llama.cpp, and others); otherwise quantise with a method your
  library supports, starting at 8 bits, then try 4 bits if quality holds and you need more memory. Calibration-based
  methods tend to preserve quality better at 4 bits
  ([quantise a model](https://greenai.guide/how-do-i/quantise-a-model/)).
- Dettmers and colleagues showed with LLM.int8() that 8-bit inference can cut the memory needed by half while
  retaining full-precision performance, for models up to 175 billion parameters; UNESCO and University College
  London report that compression such as quantisation can save up to 44% of energy
  ([quantise a model](https://greenai.guide/how-do-i/quantise-a-model/)).
- Not always faster: if a workload is not limited by GPU memory, quantisation can add latency through the extra
  quantise and dequantise steps. On CPUs, gains depend on integer dot-product instructions.
- Run the quantised and original models on the same evaluation set; measure energy and latency per request at the
  real batch size before switching.

## Speculative decoding

A small draft model from the same family proposes several tokens; the large model checks them in one pass and keeps
those it agrees with. Output is the same as the large model alone. Leviathan, Kalman and Matias showed a 2 to 3
times speed-up on T5-XXL with identical outputs
([use speculative decoding](https://greenai.guide/how-do-i/use-speculative-decoding/)).

- Faster is not automatically greener: two models now run, and the large one does extra checking. The saving
  depends on acceptance rate, batch size and hardware. Measure energy per request directly.
- The draft model must share the target's tokeniser and be small enough not to slow everything down.
- Test on a workload like production; acceptance rates vary by task.
- Prompt lookup decoding drafts from text already in the prompt and suits editing and summarising.

Early exit (adaptive depth per token) is a related option when you control the stack; the same measure-energy rule
applies.

## Idle GPUs and notebooks

An idle GPU still draws power and ties up hardware that took energy to make
([stop GPUs sitting idle](https://greenai.guide/how-do-i/stop-gpus-sitting-idle/)).

- Make on-demand the default: pipelines and training jobs start resources when triggered and release them when done.
- Auto-shutdown on notebooks and dev GPUs after a set idle period; they are the most commonly forgotten users.
- Scale non-production environments to zero out of hours (on Kubernetes, KEDA's cron scaler can do this); give
  temporary environments an automatic destroy date.
- Do not keep a model loaded permanently for an internal tool used a few times a day; do not reserve big GPUs
  "just in case".
- Share a pool or queue rather than one GPU per person; report idle GPU-hours per team next to cost.

In code review, look for: replica minimums above zero on non-production deployments, notebook images without an
idle timeout, long-lived dev instances with no destroy date, and services that load a model at start-up and hold it
regardless of traffic.

## Training and fine-tuning (when the code trains)

Briefly, from [efficient AI training and inference](https://greenai.guide/practice/efficient-training-and-inference/):
reuse a pre-trained model and fine-tune adapters (LoRA, QLoRA) before training from scratch; use retrieval for facts
that change; test pruning, quantisation or distillation against the quality bar; use mixed precision; checkpoint
long jobs (including optimiser state) so they can pause and resume against a carbon-intensity forecast; record
energy next to accuracy in results. Carbon-aware scheduling cuts emissions, not energy, so do it on top of
efficiency work, never instead of it.

## Common mistakes

- Treating speed as energy.
- Benchmarking at batch size one when production runs at high concurrency, or the reverse.
- Leaving replicas running overnight for traffic that is not there.
- Not warming up compiled models before measuring.
- Skipping the quality test after quantising or swapping runtimes.
