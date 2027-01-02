---
title: "llama-cli(1)"
name: "llama-cli"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llama-cli/"
description: "llama-cli – llama-cli"
---

<p>llama-cli – llama-cli</p> <h2>DESCRIPTION</h2>
<p><b>-----</b> common params <b>-----</b></p>
<p><b>-h</b>, <b>--help</b>, <b>--usage</b> print usage and exit</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>show version and build info</dd>
</dl>
<p><b>-cl</b>, <b>--cache-list</b> show list of models in cache</p>
<dl> 
<dt><b>--completion-bash</b></dt> 
<dd>print source-able bash completion script for llama.cpp</dd>
</dl>
<p><b>-t</b>, <b>--threads</b> N number of CPU threads to use during generation (default: &lt;num_cpus&gt;)</p>
<dl> 
 
<dd>(env: LLAMA_ARG_THREADS)</dd>
</dl> <h3>-tb, --threads-batch N number of threads to use during batch and prompt processing (default:</h3>
<dl> 
 
<dd>same as <b>--threads</b>)</dd>
</dl>
<p><b>-C</b>, <b>--cpu-mask</b> M CPU affinity mask: arbitrarily long hex. Complements cpu-range</p>
<dl> 
 
<dd>(default: &quot;&quot;)</dd>
</dl>
<p><b>-Cr</b>, <b>--cpu-range</b> lo-hi range of CPUs for affinity. Complements <b>--cpu-mask</b></p>
<dl> 
<dt><b>--cpu-strict</b> &lt;0|1&gt;</dt> 
<dd>use strict CPU placement (default: 0)</dd> 
<dt><b>--prio</b> N</dt> 
<dd>set process/thread priority : low(<b>-1</b>), normal(0), medium(1), high(2), realtime(3) (default: 0)</dd> 
<dt><b>--poll</b> &lt;0...100&gt;</dt> 
<dd>use polling level to wait for work (0 - no polling, default: 50)</dd>
</dl>
<p><b>-Cb</b>, <b>--cpu-mask-batch</b> M CPU affinity mask: arbitrarily long hex. Complements cpu-range-batch</p>
<dl> 
 
<dd>(default: same as <b>--cpu-mask</b>)</dd>
</dl>
<p><b>-Crb</b>, <b>--cpu-range-batch</b> lo-hi ranges of CPUs for affinity. Complements <b>--cpu-mask-batch</b></p>
<dl> 
<dt><b>--cpu-strict-batch</b> &lt;0|1&gt;</dt> 
<dd>use strict CPU placement (default: same as <b>--cpu-strict</b>)</dd> 
<dt><b>--prio-batch</b> N</dt> 
<dd>set process/thread priority : 0-normal, 1-medium, 2-high, 3-realtime (default: 0)</dd> 
<dt><b>--poll-batch</b> &lt;0|1&gt;</dt> 
<dd>use polling to wait for work (default: same as <b>--poll</b>)</dd>
</dl>
<p><b>-c</b>, <b>--ctx-size</b> N size of the prompt context (default: 0, 0 = loaded from model)</p>
<dl> 
 
<dd>(env: LLAMA_ARG_CTX_SIZE)</dd>
</dl>
<p><b>-n</b>, <b>--predict</b>, <b>--n-predict</b> N number of tokens to predict (default: <b>-1</b>, <b>-1</b> = infinity)</p>
<dl> 
 
<dd>(env: LLAMA_ARG_N_PREDICT)</dd>
</dl>
<p><b>-b</b>, <b>--batch-size</b> N logical maximum batch size (default: 2048)</p>
<dl> 
 
<dd>(env: LLAMA_ARG_BATCH)</dd>
</dl>
<p><b>-ub</b>, <b>--ubatch-size</b> N physical maximum batch size (default: 512)</p>
<dl> 
 
<dd>(env: LLAMA_ARG_UBATCH)</dd>
</dl>
<dl> 
<dt><b>--keep</b> N</dt> 
<dd>number of tokens to keep from the initial prompt (default: 0, <b>-1</b> = all)</dd> 
<dt><b>--swa-full</b></dt> 
<dd>use full-size SWA cache (default: false) [(more info)](https://github.com/ggml-org/llama.cpp/pull/13194#issuecomment-2868343055) (env: LLAMA_ARG_SWA_FULL)</dd>
</dl>
<p><b>-fa</b>, <b>--flash-attn</b> [on|off|auto] set Flash Attention use ('on', 'off', or 'auto', default: 'auto')</p>
<dl> 
 
<dd>(env: LLAMA_ARG_FLASH_ATTN)</dd>
</dl>
<p><b>-p</b>, <b>--prompt</b> PROMPT prompt to start generation with; for system message, use <b>-sys</b></p>
<dl> 
<dt><b>--perf</b>, <b>--no-perf</b></dt> 
<dd>whether to enable internal libllama performance timings (default: false) (env: LLAMA_ARG_PERF)</dd>
</dl>
<p><b>-f</b>, <b>--file</b> FNAME a file containing the prompt (default: none) <b>-bf</b>, <b>--binary-file</b> FNAME binary file containing the prompt (default: none) <b>-e</b>, <b>--escape</b>, <b>--no-escape</b> whether to process escapes sequences (\n, \r, \t, \', \&quot;, \\)</p>
<dl> 
 
<dd>(default: true)</dd>
</dl>
<dl> 
<dt><b>--rope-scaling</b> {none,linear,yarn}</dt> 
<dd>RoPE frequency scaling method, defaults to linear unless specified by the model (env: LLAMA_ARG_ROPE_SCALING_TYPE)</dd> 
<dt><b>--rope-scale</b> N</dt> 
<dd>RoPE context scaling factor, expands context by a factor of N (env: LLAMA_ARG_ROPE_SCALE)</dd> 
<dt><b>--rope-freq-base</b> N</dt> 
<dd>RoPE base frequency, used by NTK-aware scaling (default: loaded from model) (env: LLAMA_ARG_ROPE_FREQ_BASE)</dd> 
<dt><b>--rope-freq-scale</b> N</dt> 
<dd>RoPE frequency scaling factor, expands context by a factor of 1/N (env: LLAMA_ARG_ROPE_FREQ_SCALE)</dd> 
<dt><b>--yarn-orig-ctx</b> N</dt> 
<dd>YaRN: original context size of model (default: 0 = model training context size) (env: LLAMA_ARG_YARN_ORIG_CTX)</dd> 
<dt><b>--yarn-ext-factor</b> N</dt> 
<dd>YaRN: extrapolation mix factor (default: <b>-1</b>.00, 0.0 = full interpolation) (env: LLAMA_ARG_YARN_EXT_FACTOR)</dd> 
<dt><b>--yarn-attn-factor</b> N</dt> 
<dd>YaRN: scale sqrt(t) or attention magnitude (default: <b>-1</b>.00) (env: LLAMA_ARG_YARN_ATTN_FACTOR)</dd> 
<dt><b>--yarn-beta-slow</b> N</dt> 
<dd>YaRN: high correction dim or alpha (default: <b>-1</b>.00) (env: LLAMA_ARG_YARN_BETA_SLOW)</dd> 
<dt><b>--yarn-beta-fast</b> N</dt> 
<dd>YaRN: low correction dim or beta (default: <b>-1</b>.00) (env: LLAMA_ARG_YARN_BETA_FAST)</dd>
</dl>
<p><b>-kvo</b>, <b>--kv-offload</b>, <b>-nkvo</b>, <b>--no-kv-offload</b></p>
<dl> 
<dt>whether to enable KV cache offloading (default: enabled)</dt> 
<dd>(env: LLAMA_ARG_KV_OFFLOAD)</dd> 
<dt><b>--repack</b>, <b>-nr</b>, <b>--no-repack</b></dt> 
<dd>whether to enable weight repacking (default: enabled) (env: LLAMA_ARG_REPACK)</dd> 
<dt><b>--no-host</b></dt> 
<dd>bypass host buffer allowing extra buffers to be used (env: LLAMA_ARG_NO_HOST)</dd>
</dl>
<p><b>-ctk</b>, <b>--cache-type-k</b> TYPE KV cache data type for K</p>
<dl> 
<dt>allowed values: f32, f16, bf16, q8_0, q4_0, q4_1, iq4_nl, q5_0, q5_1</dt> 
<dd>(default: f16) (env: LLAMA_ARG_CACHE_TYPE_K)</dd>
</dl>
<p><b>-ctv</b>, <b>--cache-type-v</b> TYPE KV cache data type for V</p>
<dl> 
<dt>allowed values: f32, f16, bf16, q8_0, q4_0, q4_1, iq4_nl, q5_0, q5_1</dt> 
<dd>(default: f16) (env: LLAMA_ARG_CACHE_TYPE_V)</dd>
</dl>
<p><b>-dt</b>, <b>--defrag-thold</b> N KV cache defragmentation threshold (DEPRECATED)</p>
<dl> 
 
<dd>(env: LLAMA_ARG_DEFRAG_THOLD)</dd>
</dl>
<p><b>-np</b>, <b>--parallel</b> N number of parallel sequences to decode (default: 1)</p>
<dl> 
 
<dd>(env: LLAMA_ARG_N_PARALLEL)</dd>
</dl>
<dl> 
<dt><b>--mlock</b></dt> 
<dd>DEPRECATED in favor of `--load-mode`: force system to keep model in RAM rather than swapping or compressing (env: LLAMA_ARG_MLOCK)</dd> 
<dt><b>--mmap</b>, <b>--no-mmap</b></dt> 
<dd>DEPRECATED in favor of `--load-mode`: whether to memory-map model. (if mmap disabled, slower load but may reduce pageouts if not using mlock) (env: LLAMA_ARG_MMAP)</dd>
</dl>
<p><b>-dio</b>, <b>--direct-io</b>, <b>-ndio</b>, <b>--no-direct-io</b></p>
<dl> 
<dt>DEPRECATED in favor of `--load-mode`: use DirectIO if available</dt> 
<dd>(env: LLAMA_ARG_DIO)</dd>
</dl>
<p><b>-lm</b>, <b>--load-mode</b> MODE model loading mode (default: auto)</p>
<dl> 
<dt>- auto: mmap, unless a device does not support it</dt> 
<dd>- none: no special loading mode - mmap: memory-map model (if mmap disabled, slower load but may reduce pageouts if not using mlock) - mlock: force system to keep model in RAM rather than swapping or compressing - mmap+mlock: mmap + force system to keep model in RAM rather than swapping or compressing - dio: use DirectIO if available</dd>
<dd>(env: LLAMA_ARG_LOAD_MODE)</dd></dl>
<dl> 
<dt><b>--numa</b> TYPE</dt> 
<dd>attempt optimizations that help on some NUMA systems - distribute: spread execution evenly over all nodes - isolate: only spawn threads on CPUs on the node that execution started on - numactl: use the CPU map provided by numactl if run without this previously, it is recommended to drop the system page cache before using this see https://github.com/ggml-org/llama.cpp/issues/1437 (env: LLAMA_ARG_NUMA)</dd>
</dl>
<p><b>-dev</b>, <b>--device</b> &lt;dev1,dev2,..&gt; comma-separated list of devices to use for offloading (none = don't</p>
<dl> 
<dt>offload)</dt> 
<dd>use <b>--list-devices</b> to see a list of available devices (env: LLAMA_ARG_DEVICE)</dd> 
<dt><b>--list-devices</b></dt> 
<dd>print list of available devices and exit</dd>
</dl>
<p><b>-ot</b>, <b>--override-tensor</b> &lt;tensor name pattern&gt;=&lt;buffer type&gt;,...</p>
<dl> 
<dt>override tensor buffer type</dt> 
<dd>(env: LLAMA_ARG_OVERRIDE_TENSOR)</dd>
</dl>
<p><b>-cmoe</b>, <b>--cpu-moe</b> keep all Mixture of Experts (MoE) weights in the CPU</p>
<dl> 
 
<dd>(env: LLAMA_ARG_CPU_MOE)</dd>
</dl>
<p><b>-ncmoe</b>, <b>--n-cpu-moe</b> N keep the Mixture of Experts (MoE) weights of the first N layers in the</p>
<dl> 
<dt>CPU</dt> 
<dd>(env: LLAMA_ARG_N_CPU_MOE)</dd>
</dl>
<p><b>-ngl</b>, <b>--gpu-layers</b>, <b>--n-gpu-layers</b> N max. number of layers to store in VRAM, either an exact number,</p>
<dl> 
<dt>'auto', or 'all' (default: auto)</dt> 
<dd>(env: LLAMA_ARG_N_GPU_LAYERS)</dd>
</dl>
<p><b>-sm</b>, <b>--split-mode</b> {none,layer,row,tensor}</p>
<dl> 
<dt>how to split the model across multiple GPUs, one of:</dt> 
<dd>- none: use one GPU only - layer (default): split layers and KV across GPUs (pipelined) - row: split weight across GPUs by rows (parallelized) - tensor: split weights and KV across GPUs (parallelized, EXPERIMENTAL) (env: LLAMA_ARG_SPLIT_MODE)</dd>
</dl>
<p><b>-ts</b>, <b>--tensor-split</b> N0,N1,N2,... fraction of the model to offload to each GPU, comma-separated list of</p>
<dl> 
<dt>proportions, e.g. 3,1</dt> 
<dd>(env: LLAMA_ARG_TENSOR_SPLIT)</dd>
</dl>
<p><b>-mg</b>, <b>--main-gpu</b> INDEX the GPU to use for the model (with split-mode = none), or for</p>
<dl> 
<dt>intermediate results and KV (with split-mode = row) (default: 0)</dt> 
<dd>(env: LLAMA_ARG_MAIN_GPU)</dd>
</dl>
<p><b>-fit</b>, <b>--fit</b> [on|off] whether to adjust unset arguments to fit in device memory ('on' or</p>
<dl> 
<dt>'off', default: 'on')</dt> 
<dd>(env: LLAMA_ARG_FIT)</dd>
</dl>
<p><b>-fitt</b>, <b>--fit-target</b> MiB0,MiB1,MiB2,...</p>
<dl> 
<dt>target margin per device for <b>--fit</b>, comma-separated list of values,</dt> 
<dd>single value is broadcast across all devices, default: 1024 (env: LLAMA_ARG_FIT_TARGET)</dd>
</dl>
<p><b>-fitc</b>, <b>--fit-ctx</b> N minimum ctx size that can be set by <b>--fit</b> option, default: 4096</p>
<dl> 
 
<dd>(env: LLAMA_ARG_FIT_CTX)</dd>
</dl>
<dl> 
<dt><b>--check-tensors</b></dt> 
<dd>check model tensor data for invalid values (default: false)</dd> 
<dt><b>--override-kv</b> KEY=TYPE:VALUE,...</dt> 
<dd>advanced option to override model metadata by key. to specify multiple overrides, either use comma-separated values. types: int, float, bool, str. example: <b>--override-kv</b> tokenizer.ggml.add_bos_token=bool:false,tokenizer.ggml.add_eos_token=bool:false</dd> 
<dt><b>--op-offload</b>, <b>--no-op-offload</b></dt> 
<dd>whether to offload host tensor operations to device (default: true)</dd> 
<dt><b>--lora</b> FNAME</dt> 
<dd>path to LoRA adapter (use comma-separated values to load multiple adapters)</dd> 
<dt><b>--lora-scaled</b> FNAME:SCALE,...</dt> 
<dd>path to LoRA adapter with user defined scaling (format: FNAME:SCALE,...) note: use comma-separated values</dd> 
<dt><b>--control-vector</b> FNAME</dt> 
<dd>add a control vector note: use comma-separated values to add multiple control vectors</dd> 
<dt><b>--control-vector-scaled</b> FNAME:SCALE,...</dt> 
<dd>add a control vector with user defined scaling SCALE note: use comma-separated values (format: FNAME:SCALE,...)</dd> 
<dt><b>--control-vector-layer-range</b> START END</dt> 
<dd>layer range to apply the control vector(s) to, start and end inclusive</dd>
</dl>
<p><b>-m</b>, <b>--model</b> FNAME model path to load</p>
<dl> 
 
<dd>(env: LLAMA_ARG_MODEL)</dd>
</dl>
<p><b>-mu</b>, <b>--model-url</b> MODEL_URL model download url (default: unused)</p>
<dl> 
 
<dd>(env: LLAMA_ARG_MODEL_URL)</dd>
</dl>
<p><b>-dr</b>, <b>--docker-repo</b> [&lt;repo&gt;/]&lt;model&gt;[:quant]</p>
<dl> 
<dt>Docker Hub model repository. repo is optional, default to ai/. quant</dt> 
<dd>is optional, default to :latest. example: gemma3 (default: unused) (env: LLAMA_ARG_DOCKER_REPO)</dd>
</dl>
<p><b>-hf</b>, <b>-hfr</b>, <b>--hf-repo</b> &lt;user&gt;/&lt;model&gt;[:quant]</p>
<dl> 
<dt>Hugging Face model repository; quant is optional, case-insensitive,</dt> 
<dd>default to Q4_K_M, or falls back to the first file in the repo if Q4_K_M doesn't exist. mmproj is also downloaded automatically if available. to disable, add <b>--no-mmproj</b> example: ggml-org/GLM-4.7-Flash-GGUF:Q4_K_M (default: unused) (env: LLAMA_ARG_HF_REPO)</dd>
</dl>
<p><b>-hff</b>, <b>--hf-file</b> FILE Hugging Face model file. If specified, it will override the quant in</p>
<dl> 
<dt><b>--hf-repo</b> (default: unused)</dt> 
<dd>(env: LLAMA_ARG_HF_FILE)</dd>
</dl>
<p><b>-hft</b>, <b>--hf-token</b> TOKEN Hugging Face access token (default: value from HF_TOKEN environment</p>
<dl> 
<dt>variable)</dt> 
<dd>(env: HF_TOKEN)</dd> 
<dt><b>--log-disable</b></dt> 
<dd>Log disable</dd> 
<dt><b>--log-file</b> FNAME</dt> 
<dd>Log to file (env: LLAMA_ARG_LOG_FILE)</dd> 
<dt><b>--log-colors</b> [on|off|auto]</dt> 
<dd>Set colored logging ('on', 'off', or 'auto', default: 'auto') 'auto' enables colors when output is to a terminal (env: LLAMA_ARG_LOG_COLORS)</dd>
</dl>
<p><b>-v</b>, <b>--verbose</b>, <b>--log-verbose</b> Set verbosity level to infinity (i.e. log all messages, useful for</p>
<dl> 
 
<dd>debugging)</dd>
</dl>
<dl> 
<dt><b>--offline</b></dt> 
<dd>Offline mode: forces use of cache, prevents network access (env: LLAMA_ARG_OFFLINE)</dd>
</dl>
<p><b>-lv</b>, <b>--verbosity</b>, <b>--log-verbosity</b> N Set the verbosity threshold. Messages with a higher verbosity will be</p>
<dl> 
<dt>ignored. Values:</dt> 
<dd>- 0: generic output - 1: error - 2: warning - 3: info - 4: trace (more info) - 5: debug</dd>
<dd>(default: 1)</dd> 
 
<dd>(env: LLAMA_ARG_LOG_VERBOSITY)</dd></dl>
<dl> 
<dt><b>--log-prefix</b>, <b>--no-log-prefix</b></dt> 
<dd>Enable prefix in log messages (env: LLAMA_ARG_LOG_PREFIX)</dd> 
<dt><b>--log-timestamps</b>, <b>--no-log-timestamps</b></dt> 
<dd>Enable timestamps in log messages (env: LLAMA_ARG_LOG_TIMESTAMPS)</dd> 
<dt><b>--spec-draft-type-k</b>, <b>-ctkd</b>, <b>--cache-type-k-draft</b> TYPE</dt> 
<dd>KV cache data type for K for the draft model allowed values: f32, f16, bf16, q8_0, q4_0, q4_1, iq4_nl, q5_0, q5_1 (default: f16) (env: LLAMA_ARG_SPEC_DRAFT_CACHE_TYPE_K)</dd> 
<dt><b>--spec-draft-type-v</b>, <b>-ctvd</b>, <b>--cache-type-v-draft</b> TYPE</dt> 
<dd>KV cache data type for V for the draft model allowed values: f32, f16, bf16, q8_0, q4_0, q4_1, iq4_nl, q5_0, q5_1 (default: f16) (env: LLAMA_ARG_SPEC_DRAFT_CACHE_TYPE_V)</dd>
</dl>
<p><b>-----</b> sampling params <b>-----</b></p>
<dl> 
<dt><b>--samplers</b> SAMPLERS</dt> 
<dd>samplers that will be used for generation in the order, separated by ';' (default: penalties;dry;top_n_sigma;top_k;typ_p;top_p;min_p;xtc;temperature)</dd>
</dl>
<p><b>-s</b>, <b>--seed</b> SEED RNG seed (default: <b>-1</b>, use random seed for <b>-1</b>)</p>
<dl> 
<dt><b>--sampler-seq</b>, <b>--sampling-seq</b> SEQUENCE</dt> 
<dd>simplified sequence for samplers that will be used (default: edskypmxt)</dd> 
<dt><b>--ignore-eos</b></dt> 
<dd>ignore end of stream token and continue generating (implies <b>--logit-bias</b> EOS-inf)</dd> 
<dt><b>--temp</b>, <b>--temperature</b> N</dt> 
<dd>temperature (default: 0.80)</dd> 
<dt><b>--top-k</b> N</dt> 
<dd>top-k sampling (default: 40, 0 = disabled) (env: LLAMA_ARG_TOP_K)</dd> 
<dt><b>--top-p</b> N</dt> 
<dd>top-p sampling (default: 0.95, 1.0 = disabled)</dd> 
<dt><b>--min-p</b> N</dt> 
<dd>min-p sampling (default: 0.05, 0.0 = disabled)</dd> 
<dt><b>--top-nsigma</b>, <b>--top-n-sigma</b> N</dt> 
<dd>top-n-sigma sampling (default: <b>-1</b>.00, <b>-1</b>.0 = disabled)</dd> 
<dt><b>--xtc-probability</b> N</dt> 
<dd>xtc probability (default: 0.00, 0.0 = disabled)</dd> 
<dt><b>--xtc-threshold</b> N</dt> 
<dd>xtc threshold (default: 0.10, 1.0 = disabled)</dd> 
<dt><b>--typical</b>, <b>--typical-p</b> N</dt> 
<dd>locally typical sampling, parameter p (default: 1.00, 1.0 = disabled)</dd> 
<dt><b>--repeat-last-n</b> N</dt> 
<dd>last n tokens to consider for penalize (default: 64, 0 = disabled)</dd> 
<dt><b>--repeat-penalty</b> N</dt> 
<dd>penalize repeat sequence of tokens (default: 1.00, 1.0 = disabled)</dd> 
<dt><b>--presence-penalty</b> N</dt> 
<dd>repeat alpha presence penalty (default: 0.00, 0.0 = disabled)</dd> 
<dt><b>--frequency-penalty</b> N</dt> 
<dd>repeat alpha frequency penalty (default: 0.00, 0.0 = disabled)</dd> 
<dt><b>--dry-multiplier</b> N</dt> 
<dd>set DRY sampling multiplier (default: 0.00, 0.0 = disabled)</dd> 
<dt><b>--dry-base</b> N</dt> 
<dd>set DRY sampling base value (default: 1.75)</dd> 
<dt><b>--dry-allowed-length</b> N</dt> 
<dd>set allowed length for DRY sampling (default: 2)</dd> 
<dt><b>--dry-penalty-last-n</b> N</dt> 
<dd>set DRY penalty for the last n tokens (default: 64, 0 = disable)</dd> 
<dt><b>--dry-sequence-breaker</b> STRING</dt> 
<dd>add sequence breaker for DRY sampling, clearing out default breakers ('\n', ':', '&quot;', '*') in the process; use &quot;none&quot; to not use any sequence breakers</dd> 
<dt><b>--adaptive-target</b> N</dt> 
<dd>adaptive-p: select tokens near this probability (valid range 0.0 to 1.0; negative = disabled) (default: <b>-1</b>.00) [(more info)](https://github.com/ggml-org/llama.cpp/pull/17927)</dd> 
<dt><b>--adaptive-decay</b> N</dt> 
<dd>adaptive-p: decay rate for target adaptation over time. lower values are more reactive, higher values are more stable. (valid range 0.0 to 0.99) (default: 0.90)</dd> 
<dt><b>--dynatemp-range</b> N</dt> 
<dd>dynamic temperature range (default: 0.00, 0.0 = disabled)</dd> 
<dt><b>--dynatemp-exp</b> N</dt> 
<dd>dynamic temperature exponent (default: 1.00)</dd> 
<dt><b>--mirostat</b> N</dt> 
<dd>use Mirostat sampling. Top K, Nucleus and Locally Typical samplers are ignored if used. (default: 0, 0 = disabled, 1 = Mirostat, 2 = Mirostat 2.0)</dd> 
<dt><b>--mirostat-lr</b> N</dt> 
<dd>Mirostat learning rate, parameter eta (default: 0.10)</dd> 
<dt><b>--mirostat-ent</b> N</dt> 
<dd>Mirostat target entropy, parameter tau (default: 5.00)</dd>
</dl>
<p><b>-l</b>, <b>--logit-bias</b> TOKEN_ID(+/-)BIAS modifies the likelihood of token appearing in the completion,</p>
<dl> 
<dt>i.e. `--logit-bias 15043+1` to increase likelihood of token ' Hello',</dt> 
<dd>or `--logit-bias 15043-1` to decrease likelihood of token ' Hello'</dd> 
<dt><b>--grammar</b> GRAMMAR</dt> 
<dd>BNF-like grammar to constrain generations (see samples in grammars/ dir)</dd> 
<dt><b>--grammar-file</b> FNAME</dt> 
<dd>file to read grammar from</dd>
</dl>
<p><b>-j</b>, <b>--json-schema</b> SCHEMA JSON schema to constrain generations (https://json-schema.org/), e.g.</p>
<dl> 
<dt>`{}` for any JSON object</dt> 
<dd>For schemas w/ external $refs, use <b>--grammar</b> + example/json_schema_to_grammar.py instead</dd>
</dl>
<p><b>-jf</b>, <b>--json-schema-file</b> FILE File containing a JSON schema to constrain generations</p>
<dl> 
<dt>(https://json-schema.org/), e.g. `{}` for any JSON object</dt> 
<dd>For schemas w/ external $refs, use <b>--grammar</b> + example/json_schema_to_grammar.py instead</dd>
</dl>
<p><b>-bs</b>, <b>--backend-sampling</b> enable backend sampling (experimental) (default: disabled)</p>
<dl> 
 
<dd>(env: LLAMA_ARG_BACKEND_SAMPLING)</dd>
</dl>
<p><b>-----</b> speculative params <b>-----</b></p>
<dl> 
<dt><b>--spec-draft-hf</b>, <b>-hfd</b>, <b>-hfrd</b>, <b>--hf-repo-draft</b> &lt;user&gt;/&lt;model&gt;[:quant]</dt> 
<dd>Same as <b>--hf-repo</b>, but for the draft model (default: unused) (env: LLAMA_ARG_SPEC_DRAFT_HF_REPO)</dd> 
<dt><b>--spec-draft-threads</b>, <b>-td</b>, <b>--threads-draft</b> N</dt> 
<dd>number of threads to use during generation (default: same as <b>--threads</b>)</dd> 
<dt><b>--spec-draft-threads-batch</b>, <b>-tbd</b>, <b>--threads-batch-draft</b> N</dt> 
<dd>number of threads to use during batch and prompt processing (default: same as <b>--threads-draft</b>)</dd> 
<dt><b>--spec-draft-cpu-mask</b>, <b>-Cd</b>, <b>--cpu-mask-draft</b> M</dt> 
<dd>Draft model CPU affinity mask. Complements cpu-range-draft (default: same as <b>--cpu-mask</b>)</dd> 
<dt><b>--spec-draft-cpu-range</b>, <b>-Crd</b>, <b>--cpu-range-draft</b> lo-hi</dt> 
<dd>Ranges of CPUs for affinity. Complements <b>--cpu-mask-draft</b></dd> 
<dt><b>--spec-draft-cpu-strict</b>, <b>--cpu-strict-draft</b> &lt;0|1&gt;</dt> 
<dd>Use strict CPU placement for draft model (default: same as <b>--cpu-strict</b>)</dd> 
<dt><b>--spec-draft-prio</b>, <b>--prio-draft</b> N</dt> 
<dd>set draft process/thread priority : 0-normal, 1-medium, 2-high, 3-realtime (default: 0)</dd> 
<dt><b>--spec-draft-poll</b>, <b>--poll-draft</b> &lt;0|1&gt;</dt> 
<dd>Use polling to wait for draft model work (default: same as <b>--poll</b>)</dd> 
<dt><b>--spec-draft-cpu-mask-batch</b>, <b>-Cbd</b>, <b>--cpu-mask-batch-draft</b> M</dt> 
<dd>Draft model CPU affinity mask. Complements cpu-range-draft (default: same as <b>--cpu-mask</b>)</dd> 
<dt><b>--spec-draft-cpu-strict-batch</b>, <b>--cpu-strict-batch-draft</b> &lt;0|1&gt;</dt> 
<dd>Use strict CPU placement for draft model (default: <b>--cpu-strict-draft</b>)</dd> 
<dt><b>--spec-draft-prio-batch</b>, <b>--prio-batch-draft</b> N</dt> 
<dd>set draft process/thread priority : 0-normal, 1-medium, 2-high, 3-realtime (default: 0)</dd> 
<dt><b>--spec-draft-poll-batch</b>, <b>--poll-batch-draft</b> &lt;0|1&gt;</dt> 
<dd>Use polling to wait for draft model work (default: <b>--poll-draft</b>)</dd> 
<dt><b>--spec-draft-override-tensor</b>, <b>-otd</b>, <b>--override-tensor-draft</b> &lt;tensor name pattern&gt;=&lt;buffer type&gt;,...</dt> 
<dd>override tensor buffer type for draft model</dd> 
<dt><b>--spec-draft-cpu-moe</b>, <b>-cmoed</b>, <b>--cpu-moe-draft</b></dt> 
<dd>keep all Mixture of Experts (MoE) weights in the CPU for the draft model (env: LLAMA_ARG_SPEC_DRAFT_CPU_MOE)</dd> 
<dt><b>--spec-draft-n-cpu-moe</b>, <b>--spec-draft-ncmoe</b>, <b>-ncmoed</b>, <b>--n-cpu-moe-draft</b> N</dt> 
<dd>keep the Mixture of Experts (MoE) weights of the first N layers in the CPU for the draft model (env: LLAMA_ARG_SPEC_DRAFT_N_CPU_MOE)</dd> 
<dt><b>--spec-draft-n-max</b> N</dt> 
<dd>number of tokens to draft for speculative decoding (default: 3) (env: LLAMA_ARG_SPEC_DRAFT_N_MAX)</dd> 
<dt><b>--spec-draft-n-min</b> N</dt> 
<dd>minimum number of draft tokens to use for speculative decoding (default: 0) (env: LLAMA_ARG_SPEC_DRAFT_N_MIN)</dd> 
<dt><b>--spec-draft-p-split</b>, <b>--draft-p-split</b> P</dt> 
<dd>speculative decoding split probability (default: 0.10) (env: LLAMA_ARG_SPEC_DRAFT_P_SPLIT)</dd> 
<dt><b>--spec-draft-p-min</b>, <b>--draft-p-min</b> P</dt> 
<dd>minimum speculative decoding probability (greedy) (default: 0.00) (env: LLAMA_ARG_SPEC_DRAFT_P_MIN)</dd> 
<dt><b>--spec-draft-backend-sampling</b>, <b>--no-spec-draft-backend-sampling</b></dt> 
<dd>offload draft sampling to the backend (default: enabled) (env: LLAMA_ARG_SPEC_DRAFT_BACKEND_SAMPLING)</dd> 
<dt><b>--spec-draft-device</b>, <b>-devd</b>, <b>--device-draft</b> &lt;dev1,dev2,..&gt;</dt> 
<dd>comma-separated list of devices to use for offloading the draft model (none = don't offload) use <b>--list-devices</b> to see a list of available devices</dd> 
<dt><b>--spec-draft-ngl</b>, <b>-ngld</b>, <b>--gpu-layers-draft</b>, <b>--n-gpu-layers-draft</b> N</dt> 
<dd>max. number of draft model layers to store in VRAM, either an exact number, 'auto', or 'all' (default: auto) (env: LLAMA_ARG_N_GPU_LAYERS_DRAFT)</dd> 
<dt><b>--spec-draft-model</b>, <b>-md</b>, <b>--model-draft</b> FNAME</dt> 
<dd>draft model for speculative decoding (default: unused) (env: LLAMA_ARG_SPEC_DRAFT_MODEL)</dd> 
<dt><b>--spec-type</b> none,draft-simple,draft-eagle3,draft-mtp,draft-dflash,draft-dspark,ngram-simple,ngram-map-k,ngram-map-k4v,ngram-mod,ngram-cache</dt> 
<dd>comma-separated list of types of speculative decoding to use (default: none)</dd>
<dd>(env: LLAMA_ARG_SPEC_TYPE)</dd></dl>
<dl> 
<dt><b>--spec-ngram-mod-n-min</b> N</dt> 
<dd>minimum number of ngram tokens to use for ngram-based speculative decoding (default: 48)</dd> 
<dt><b>--spec-ngram-mod-n-max</b> N</dt> 
<dd>maximum number of ngram tokens to use for ngram-based speculative decoding (default: 64)</dd> 
<dt><b>--spec-ngram-mod-n-match</b> N</dt> 
<dd>ngram-mod lookup length (default: 24)</dd> 
<dt><b>--spec-ngram-simple-size-n</b> N</dt> 
<dd>ngram size N for ngram-simple speculative decoding, length of lookup n-gram (default: 12)</dd> 
<dt><b>--spec-ngram-simple-size-m</b> N</dt> 
<dd>ngram size M for ngram-simple speculative decoding, length of draft m-gram (default: 48)</dd> 
<dt><b>--spec-ngram-simple-min-hits</b> N</dt> 
<dd>minimum hits for ngram-simple speculative decoding (default: 1)</dd> 
<dt><b>--spec-ngram-map-k-size-n</b> N</dt> 
<dd>ngram size N for ngram-map-k speculative decoding, length of lookup n-gram (default: 12)</dd> 
<dt><b>--spec-ngram-map-k-size-m</b> N</dt> 
<dd>ngram size M for ngram-map-k speculative decoding, length of draft m-gram (default: 48)</dd> 
<dt><b>--spec-ngram-map-k-min-hits</b> N</dt> 
<dd>minimum hits for ngram-map-k speculative decoding (default: 1)</dd> 
<dt><b>--spec-ngram-map-k4v-size-n</b> N</dt> 
<dd>ngram size N for ngram-map-k4v speculative decoding, length of lookup n-gram (default: 12)</dd> 
<dt><b>--spec-ngram-map-k4v-size-m</b> N</dt> 
<dd>ngram size M for ngram-map-k4v speculative decoding, length of draft m-gram (default: 48)</dd> 
<dt><b>--spec-ngram-map-k4v-min-hits</b> N</dt> 
<dd>minimum hits for ngram-map-k4v speculative decoding (default: 1)</dd> 
<dt><b>--draft</b>, <b>--draft-n</b>, <b>--draft-max</b> N</dt> 
<dd>the argument has been removed. use <b>--spec-draft-n-max</b> or <b>--spec-ngram-mod-n-max</b> (env: LLAMA_ARG_DRAFT_MAX)</dd> 
<dt><b>--draft-min</b>, <b>--draft-n-min</b> N</dt> 
<dd>the argument has been removed. use <b>--spec-draft-n-min</b> or <b>--spec-ngram-mod-n-min</b> (env: LLAMA_ARG_DRAFT_MIN)</dd>
</dl>
<p><b>-----</b> example-specific params <b>-----</b></p>
<dl> 
<dt><b>--server-base</b> URL</dt> 
<dd>connect to this server instead of starting a new one, example: 'http://localhost:8080' (default: none)</dd> 
<dt><b>--verbose-prompt</b></dt> 
<dd>print a verbose prompt before generation (default: false)</dd> 
<dt><b>--display-prompt</b>, <b>--no-display-prompt</b></dt> 
<dd>whether to print prompt at generation (default: true)</dd>
</dl>
<p><b>-co</b>, <b>--color</b> [on|off|auto] Colorize output to distinguish prompt and user input from generations</p>
<dl> 
<dt>('on', 'off', or 'auto', default: 'auto')</dt> 
<dd>'auto' enables colors when output is to a terminal</dd>
</dl>
<p><b>-ctxcp</b>, <b>--ctx-checkpoints</b>, <b>--swa-checkpoints</b> N</p>
<dl> 
<dt>max number of context checkpoints to create per slot (default:</dt> 
<dd>32)[(more info)](https://github.com/ggml-org/llama.cpp/pull/15293) (env: LLAMA_ARG_CTX_CHECKPOINTS)</dd>
</dl>
<p><b>-cram</b>, <b>--cache-ram</b> N set the maximum cache size in MiB (default: 8192, <b>-1</b> - no limit, 0 -</p>
<dl> 
<dt>disable)[(more</dt> 
<dd>info)](https://github.com/ggml-org/llama.cpp/pull/16391) (env: LLAMA_ARG_CACHE_RAM)</dd> 
<dt><b>--context-shift</b>, <b>--no-context-shift</b></dt> 
<dd>whether to use context shift on infinite text generation (default: disabled) (env: LLAMA_ARG_CONTEXT_SHIFT)</dd>
</dl>
<p><b>-sys</b>, <b>--system-prompt</b> PROMPT system prompt to use with model (if applicable, depending on chat</p>
<dl> 
 
<dd>template)</dd>
</dl>
<dl> 
<dt><b>--show-timings</b>, <b>--no-show-timings</b></dt> 
<dd>whether to show timing information after each response (default: true) (env: LLAMA_ARG_SHOW_TIMINGS)</dd>
</dl>
<p><b>-sysf</b>, <b>--system-prompt-file</b> FNAME a file containing the system prompt (default: none) <b>-r</b>, <b>--reverse-prompt</b> PROMPT halt generation at PROMPT, return control in interactive mode <b>-sp</b>, <b>--special</b> special tokens output enabled (default: false) <b>-cnv</b>, <b>--conversation</b>, <b>-no-cnv</b>, <b>--no-conversation</b></p>
<dl> 
<dt>whether to run in conversation mode:</dt> 
<dd>- does not print special tokens and suffix/prefix - interactive mode is also enabled (default: auto enabled if chat template is available)</dd>
</dl>
<p><b>-st</b>, <b>--single-turn</b> run conversation for a single turn only, then exit when done</p>
<dl> 
<dt>will not be interactive if first turn is predefined with <b>--prompt</b></dt> 
<dd>(default: false)</dd>
</dl>
<p><b>-mli</b>, <b>--multiline-input</b> allows you to write or paste multiple lines without ending each in '\'</p>
<dl> 
<dt><b>--warmup</b>, <b>--no-warmup</b></dt> 
<dd>whether to perform warmup with an empty run (default: enabled)</dd>
</dl>
<p><b>-mm</b>, <b>--mmproj</b> FILE path to a multimodal projector file. see tools/mtmd/README.md</p>
<dl> 
<dt>note: if <b>-hf</b> is used, this argument can be omitted</dt> 
<dd>(env: LLAMA_ARG_MMPROJ)</dd>
</dl>
<p><b>-mmu</b>, <b>--mmproj-url</b> URL URL to a multimodal projector file. see tools/mtmd/README.md</p>
<dl> 
 
<dd>(env: LLAMA_ARG_MMPROJ_URL)</dd>
</dl>
<dl> 
<dt><b>--mmproj-auto</b>, <b>--no-mmproj</b>, <b>--no-mmproj-auto</b></dt> 
<dd>whether to use multimodal projector file (if available), useful when using <b>-hf</b> (default: enabled) (env: LLAMA_ARG_MMPROJ_AUTO)</dd> 
<dt><b>--mmproj-offload</b>, <b>--no-mmproj-offload</b></dt> 
<dd>whether to enable GPU offloading for multimodal projector (default: enabled) (env: LLAMA_ARG_MMPROJ_OFFLOAD)</dd> 
<dt><b>--image</b>, <b>--audio</b>, <b>--video</b> FILE</dt> 
<dd>path to an image, audio, or video file. use with multimodal models, use comma-separated values for multiple files</dd> 
<dt><b>--image-min-tokens</b> N</dt> 
<dd>minimum number of tokens each image can take, only used by vision models with dynamic resolution (default: read from model) (env: LLAMA_ARG_IMAGE_MIN_TOKENS)</dd> 
<dt><b>--image-max-tokens</b> N</dt> 
<dd>maximum number of tokens each image can take, only used by vision models with dynamic resolution (default: read from model) (env: LLAMA_ARG_IMAGE_MAX_TOKENS)</dd>
</dl>
<p><b>-o</b>, <b>--output</b>, <b>--output-file</b> FNAME output file (default: '')</p>
<dl> 
<dt><b>--chat-template-kwargs</b> STRING</dt> 
<dd>sets additional params for the json template parser, must be a valid json object string, e.g. '{&quot;key1&quot;:&quot;value1&quot;,&quot;key2&quot;:&quot;value2&quot;}' (env: LLAMA_ARG_CHAT_TEMPLATE_KWARGS)</dd> 
<dt><b>--jinja</b>, <b>--no-jinja</b></dt> 
<dd>whether to use jinja template engine for chat (default: enabled) (env: LLAMA_ARG_JINJA)</dd> 
<dt><b>--reasoning-format</b> FORMAT</dt> 
<dd>controls whether thought tags are allowed and/or extracted from the response, and in which format they're returned; one of: - none: leaves thoughts unparsed in `message.content` - deepseek: puts thoughts in `message.reasoning_content` - deepseek-legacy: keeps `&lt;think&gt;` tags in `message.content` while also populating `message.reasoning_content` (default: auto) (env: LLAMA_ARG_THINK)</dd>
</dl> <h3>-rea, --reasoning [on|off|auto] Use reasoning/thinking in the chat ('on', 'off', or 'auto', default:</h3>
<dl> 
<dt>'auto' (detect from template))</dt> 
<dd>(env: LLAMA_ARG_REASONING)</dd> 
<dt><b>--reasoning-effort</b> LEVEL</dt> 
<dd>reasoning effort level given to the chat template: 'default' to keep the template default, or a level such as 'minimal', 'low', 'medium', 'high', 'xhigh' or 'max' (default: default) (env: LLAMA_ARG_REASONING_EFFORT)</dd> 
<dt><b>--reasoning-budget</b> N</dt> 
<dd>token budget for thinking: <b>-1</b> for unrestricted, 0 for immediate end, N&gt;0 for token budget (default: <b>-1</b>) (env: LLAMA_ARG_THINK_BUDGET)</dd> 
<dt><b>--reasoning-budget-message</b> MESSAGE</dt> 
<dd>message injected before the end-of-thinking tag when reasoning budget is exhausted (default: none) (env: LLAMA_ARG_THINK_BUDGET_MESSAGE)</dd> 
<dt><b>--reasoning-preserve</b>, <b>--no-reasoning-preserve</b></dt> 
<dd>preserve reasoning trace in the full history, not just the last assistant message (default: template default) compatible with certain templates having 'supports_preserve_reasoning' capability example: https://docs.z.ai/guides/capabilities/thinking-mode#preserved-thinking (env: LLAMA_ARG_REASONING_PRESERVE)</dd> 
<dt><b>--chat-template</b> JINJA_TEMPLATE</dt> 
<dd>set custom jinja chat template (default: template taken from model's metadata) if suffix/prefix are specified, template will be disabled only commonly used templates are accepted (unless <b>--jinja</b> is set before this flag): list of built-in templates: bailing, bailing-think, bailing2, chatglm3, chatglm4, chatml, command-r, deepseek, deepseek-ocr, deepseek2, deepseek3, exaone-moe, exaone3, exaone4, falcon3, gemma, gigachat, glmedge, gpt-oss, granite, granite-4.0, granite-4.1, grok-2, hunyuan-dense, hunyuan-moe, hunyuan-vl, kimi-k2, llama2, llama2-sys, llama2-sys-bos, llama2-sys-strip, llama3, llama4, megrez, minicpm, mistral-v1, mistral-v3, mistral-v3-tekken, mistral-v7, mistral-v7-tekken, monarch, openchat, orion, pangu-embedded, phi3, phi4, rwkv-world, seed_oss, smolvlm, solar-open, vicuna, vicuna-orca, yandex, zephyr (env: LLAMA_ARG_CHAT_TEMPLATE)</dd> 
<dt><b>--chat-template-file</b> JINJA_TEMPLATE_FILE</dt> 
<dd>set custom jinja chat template file (default: template taken from model's metadata) if suffix/prefix are specified, template will be disabled only commonly used templates are accepted (unless <b>--jinja</b> is set before this flag): list of built-in templates: bailing, bailing-think, bailing2, chatglm3, chatglm4, chatml, command-r, deepseek, deepseek-ocr, deepseek2, deepseek3, exaone-moe, exaone3, exaone4, falcon3, gemma, gigachat, glmedge, gpt-oss, granite, granite-4.0, granite-4.1, grok-2, hunyuan-dense, hunyuan-moe, hunyuan-vl, kimi-k2, llama2, llama2-sys, llama2-sys-bos, llama2-sys-strip, llama3, llama4, megrez, minicpm, mistral-v1, mistral-v3, mistral-v3-tekken, mistral-v7, mistral-v7-tekken, monarch, openchat, orion, pangu-embedded, phi3, phi4, rwkv-world, seed_oss, smolvlm, solar-open, vicuna, vicuna-orca, yandex, zephyr (env: LLAMA_ARG_CHAT_TEMPLATE_FILE)</dd> 
<dt><b>--skip-chat-parsing</b>, <b>--no-skip-chat-parsing</b></dt> 
<dd>force a pure content parser, even if a Jinja template is specified; model will output everything in the content section, including any reasoning and/or tool calls (default: disabled) (env: LLAMA_ARG_SKIP_CHAT_PARSING)</dd> 
<dt><b>--simple-io</b></dt> 
<dd>use basic IO for better compatibility in subprocesses and limited consoles</dd> 
<dt><b>--log-prompts-dir</b> PATH</dt> 
<dd>Log prompts to directory (auto-created if not present; only used for debugging, default: disabled)</dd> 
<dt><b>--gpt-oss-20b-default</b></dt> 
<dd>use gpt-oss-20b (note: can download weights from the internet)</dd> 
<dt><b>--gpt-oss-120b-default</b></dt> 
<dd>use gpt-oss-120b (note: can download weights from the internet)</dd> 
<dt><b>--vision-gemma-4b-default</b></dt> 
<dd>use Gemma 3 4B QAT (note: can download weights from the internet)</dd> 
<dt><b>--vision-gemma-12b-default</b></dt> 
<dd>use Gemma 3 12B QAT (note: can download weights from the internet)</dd> 
<dt><b>--spec-default</b></dt> 
<dd>enable default speculative decoding config</dd>
</dl>
