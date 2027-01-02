---
title: "llama-bench(1)"
name: "llama-bench"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llama-bench/"
description: "llama-bench – llama-bench"
---

<p>llama-bench – llama-bench</p> <h2>DESCRIPTION</h2>
<p>usage: llama-bench [options]</p> <h3>options:</h3>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
<dt><b>--numa</b> &lt;distribute|isolate|numactl&gt;</dt> 
<dd>numa mode (default: disabled)</dd> 
<dt><b>-r</b>, <b>--repetitions</b> &lt;n&gt;</dt> 
<dd>number of times to repeat each test (default: 5)</dd> 
<dt><b>--prio</b> &lt;-1|0|1|2|3&gt;</dt> 
<dd>process/thread priority (default: 0)</dd> 
<dt><b>--delay</b> &lt;0...N&gt; (seconds)</dt> 
<dd>delay between each test (default: 0)</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;csv|json|jsonl|md|sql&gt;</dt> 
<dd>output format printed to stdout (default: md)</dd> 
<dt><b>-oe</b>, <b>--output-err</b> &lt;csv|json|jsonl|md|sql&gt;</dt> 
<dd>output format printed to stderr (default: none)</dd> 
<dt><b>--list-devices</b></dt> 
<dd>list available devices and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose output</dd> 
<dt><b>--progress</b></dt> 
<dd>print test progress indicators</dd> 
<dt><b>--no-warmup</b></dt> 
<dd>skip warmup runs before benchmarking</dd> 
<dt><b>-fitt</b>, <b>--fit-target</b> &lt;MiB&gt;</dt> 
<dd>fit model to device memory with this margin per device in MiB (default: off)</dd> 
<dt><b>-fitc</b>, <b>--fit-ctx</b> &lt;n&gt;</dt> 
<dd>minimum ctx size for <b>--fit-target</b> (default: 4096)</dd>
</dl> <h3>test parameters:</h3>
<dl> 
<dt><b>-m</b>, <b>--model</b> &lt;filename&gt;</dt> 
<dd>(default: models/7B/ggml-model-q4_0.gguf)</dd> 
<dt><b>-hf</b>, <b>-hfr</b>, <b>--hf-repo</b> &lt;user&gt;/&lt;model&gt;[:quant]</dt> 
<dd>Hugging Face model repository; quant is optional, case-insensitive default to Q4_K_M, or falls back to the first file in the repo if Q4_K_M doesn't exist. example: ggml-org/GLM-4.7-Flash-GGUF:Q4_K_M (default: unused)</dd> 
<dt><b>-hff</b>, <b>--hf-file</b> &lt;file&gt;</dt> 
<dd>Hugging Face model file. If specified, it will override the quant in <b>--hf-repo</b> (default: unused)</dd> 
<dt><b>-hft</b>, <b>--hf-token</b> &lt;token&gt;</dt> 
<dd>Hugging Face access token (default: value from HF_TOKEN environment variable)</dd> 
<dt><b>--offline</b></dt> 
<dd>Offline mode: forces use of cache, prevents network access (default: disabled)</dd> 
<dt><b>-p</b>, <b>--n-prompt</b> &lt;n&gt;</dt> 
<dd>(default: 512)</dd> 
<dt><b>-n</b>, <b>--n-gen</b> &lt;n&gt;</dt> 
<dd>(default: 128)</dd> 
<dt><b>-pg</b> &lt;pp,tg&gt;</dt> 
<dd>(default: )</dd> 
<dt><b>-d</b>, <b>--n-depth</b> &lt;n&gt;</dt> 
<dd>(default: 0)</dd> 
<dt><b>-b</b>, <b>--batch-size</b> &lt;n&gt;</dt> 
<dd>(default: 2048)</dd> 
<dt><b>-ub</b>, <b>--ubatch-size</b> &lt;n&gt;</dt> 
<dd>(default: 512)</dd> 
<dt><b>-ctk</b>, <b>--cache-type-k</b> &lt;t&gt;</dt> 
<dd>(default: f16)</dd> 
<dt><b>-ctv</b>, <b>--cache-type-v</b> &lt;t&gt;</dt> 
<dd>(default: f16)</dd> 
<dt><b>-t</b>, <b>--threads</b> &lt;n&gt;</dt> 
<dd>(default: &lt;num_cpus&gt;)</dd> 
<dt><b>-C</b>, <b>--cpu-mask</b> &lt;hex,hex&gt;</dt> 
<dd>(default: 0x0)</dd> 
<dt><b>--cpu-strict</b> &lt;0|1&gt;</dt> 
<dd>(default: 0)</dd> 
<dt><b>--poll</b> &lt;0...100&gt;</dt> 
<dd>(default: 50)</dd> 
<dt><b>-ngl</b>, <b>--n-gpu-layers</b> &lt;n&gt;</dt> 
<dd>(default: <b>-1</b>)</dd> 
<dt><b>-ncmoe</b>, <b>--n-cpu-moe</b> &lt;n&gt;</dt> 
<dd>(default: 0)</dd> 
<dt><b>-sm</b>, <b>--split-mode</b> &lt;none|layer|row|tensor&gt;</dt> 
<dd>(default: layer)</dd> 
<dt><b>-mg</b>, <b>--main-gpu</b> &lt;i&gt;</dt> 
<dd>(default: 0)</dd> 
<dt><b>-nkvo</b>, <b>--no-kv-offload</b> &lt;0|1&gt;</dt> 
<dd>(default: 0)</dd> 
<dt><b>-fa</b>, <b>--flash-attn</b> &lt;on|off|auto&gt;</dt> 
<dd>(default: auto)</dd> 
<dt><b>-dev</b>, <b>--device</b> &lt;dev0/dev1/...&gt;</dt> 
<dd>(default: auto)</dd>
</dl>
<p><b>-lm</b>, <b>--load-mode</b> &lt;auto|none|mmap|mlock|mmap+mlock|dio&gt; (default: auto)</p>
<dl> 
<dt><b>-mmp</b>, <b>--mmap</b> &lt;0|1&gt;</dt> 
<dd>(DEPRECATED IN FAVOUR OF <b>--load-mode</b>)</dd> 
<dt><b>-dio</b>, <b>--direct-io</b> &lt;0|1&gt;</dt> 
<dd>(DEPRECATED IN FAVOUR OF <b>--load-mode</b>)</dd> 
<dt><b>-embd</b>, <b>--embeddings</b> &lt;0|1&gt;</dt> 
<dd>(default: 0)</dd> 
<dt><b>-ts</b>, <b>--tensor-split</b> &lt;ts0/ts1/..&gt;</dt> 
<dd>(default: 0)</dd> 
<dt><b>-ot</b> <b>--override-tensor</b> &lt;tensor name pattern&gt;=&lt;buffer type&gt;;...</dt> 
<dd>(default: disabled)</dd> 
<dt><b>-nopo</b>, <b>--no-op-offload</b> &lt;0|1&gt;</dt> 
<dd>(default: 0)</dd> 
<dt><b>--no-host</b> &lt;0|1&gt;</dt> 
<dd>(default: 0)</dd>
</dl>
<p>Multiple values can be given for each parameter by separating them with ',' or by specifying the parameter multiple times. Ranges can be given as 'first-last' or 'first-last+step' or 'first-last*mult'.</p>
