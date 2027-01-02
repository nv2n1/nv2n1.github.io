---
title: "llama-quantize(1)"
name: "llama-quantize"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llama-quantize/"
description: "llama-quantize – llama-quantize"
---

<p>llama-quantize – llama-quantize</p> <h2>DESCRIPTION</h2>
<p>usage: llama-quantize [--help] [--allow-requantize] [--leave-output-tensor] [--pure] [--imatrix] [--include-weights]</p>
<dl> 
 
<dd>[--exclude-weights] [--output-tensor-type] [--token-embedding-type] [--tensor-type] [--tensor-type-file] [--prune-layers] [--keep-split] [--override-kv] [--dry-run] model-f32.gguf [model-quant.gguf] type [nthreads]</dd>
</dl>
<dl> 
<dt><b>--allow-requantize</b></dt> 
<dd>allow requantizing tensors that have already been quantized WARNING: this can severely reduce quality compared to quantizing</dd>
<dd>from 16bit or 32bit!</dd></dl>
<dl> 
<dt><b>--leave-output-tensor</b></dt> 
<dd>leave output.weight un(re)quantized increases model size but may also increase quality, especially when requantizing</dd> 
<dt><b>--pure</b></dt> 
<dd>disable k-quant mixtures and quantize all tensors to the same type</dd> 
<dt><b>--imatrix</b> file_name</dt> 
<dd>use data in file_name as importance matrix for quant optimizations</dd> 
<dt><b>--include-weights</b> tensor_name</dt> 
<dd>use importance matrix for this/these tensor(s)</dd> 
<dt><b>--exclude-weights</b> tensor_name</dt> 
<dd>do not use importance matrix for this/these tensor(s)</dd> 
<dt><b>--output-tensor-type</b> ggml_type</dt> 
<dd>use this ggml_type for the output.weight tensor</dd> 
<dt><b>--token-embedding-type</b> ggml_type</dt> 
<dd>use this ggml_type for the token embeddings tensor</dd> 
<dt><b>--tensor-type</b> tensor_name=ggml_type</dt> 
<dd>quantize this tensor to this ggml_type this is an advanced option to selectively quantize tensors. may be specified multiple times. example: <b>--tensor-type</b> attn_q=q8_0</dd> 
<dt><b>--tensor-type-file</b> tensor_types.txt</dt> 
<dd>list of tensors to quantize to a specific ggml_type this is an advanced option to selectively quantize a long list of tensors. the file should use the same format as above, separated by spaces or newlines.</dd> 
<dt><b>--prune-layers</b> L0,L1,L2...</dt> 
<dd>comma-separated list of layer numbers to prune from the model WARNING: this is an advanced option, use with care.</dd> 
<dt><b>--keep-split</b></dt> 
<dd>generate quantized model in the same shards as input</dd> 
<dt><b>--override-kv</b> KEY=TYPE:VALUE</dt> 
<dd>override model metadata by key in the quantized model. may be specified multiple times. WARNING: this is an advanced option, use with care.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>calculate and show the final quantization size without performing quantization example: llama-quantize <b>--dry-run</b> model-f32.gguf Q4_K</dd>
</dl>
<p>note: <b>--include-weights</b> and <b>--exclude-weights</b> cannot be used together</p>
<p><b>-----------------------------------------------------------------------------</b></p>
<dl> 
 
<dd>allowed quantization types</dd>
</dl>
<p><b>-----------------------------------------------------------------------------</b></p>
<dl> 
<dt>40</dt> 
<dd>or Q1_0 : 1.125 bpw quantization</dd> 
<dt>41</dt> 
<dd>or Q2_0 : 2.25 bpw quantization (group 64)</dd> 
<dt>2</dt> 
<dd>or Q4_0 : 4.34G, +0.4685 ppl @ Llama-3-8B</dd> 
<dt>3</dt> 
<dd>or Q4_1 : 4.78G, +0.4511 ppl @ Llama-3-8B</dd> 
<dt>38</dt> 
<dd>or MXFP4_MOE : MXFP4 MoE</dd> 
<dt>8</dt> 
<dd>or Q5_0 : 5.21G, +0.1316 ppl @ Llama-3-8B</dd> 
<dt>9</dt> 
<dd>or Q5_1 : 5.65G, +0.1062 ppl @ Llama-3-8B</dd> 
<dt>19</dt> 
<dd>or IQ2_XXS : 2.06 bpw quantization</dd> 
<dt>20</dt> 
<dd>or IQ2_XS : 2.31 bpw quantization</dd> 
<dt>28</dt> 
<dd>or IQ2_S : 2.5 bpw quantization</dd> 
<dt>29</dt> 
<dd>or IQ2_M : 2.7 bpw quantization</dd> 
<dt>24</dt> 
<dd>or IQ1_S : 1.56 bpw quantization</dd> 
<dt>31</dt> 
<dd>or IQ1_M : 1.75 bpw quantization</dd> 
<dt>36</dt> 
<dd>or TQ1_0 : 1.69 bpw ternarization</dd> 
<dt>37</dt> 
<dd>or TQ2_0 : 2.06 bpw ternarization</dd> 
<dt>10</dt> 
<dd>or Q2_K : 2.96G, +3.5199 ppl @ Llama-3-8B</dd> 
<dt>21</dt> 
<dd>or Q2_K_S : 2.96G, +3.1836 ppl @ Llama-3-8B</dd> 
<dt>23</dt> 
<dd>or IQ3_XXS : 3.06 bpw quantization</dd> 
<dt>26</dt> 
<dd>or IQ3_S : 3.44 bpw quantization</dd> 
<dt>27</dt> 
<dd>or IQ3_M : 3.66 bpw quantization mix</dd> 
<dt>12</dt> 
<dd>or Q3_K : alias for Q3_K_M</dd> 
<dt>22</dt> 
<dd>or IQ3_XS : 3.3 bpw quantization</dd> 
<dt>11</dt> 
<dd>or Q3_K_S : 3.41G, +1.6321 ppl @ Llama-3-8B</dd> 
<dt>12</dt> 
<dd>or Q3_K_M : 3.74G, +0.6569 ppl @ Llama-3-8B</dd> 
<dt>13</dt> 
<dd>or Q3_K_L : 4.03G, +0.5562 ppl @ Llama-3-8B</dd> 
<dt>25</dt> 
<dd>or IQ4_NL : 4.50 bpw non-linear quantization</dd> 
<dt>30</dt> 
<dd>or IQ4_XS : 4.25 bpw non-linear quantization</dd> 
<dt>15</dt> 
<dd>or Q4_K : alias for Q4_K_M</dd> 
<dt>14</dt> 
<dd>or Q4_K_S : 4.37G, +0.2689 ppl @ Llama-3-8B</dd> 
<dt>15</dt> 
<dd>or Q4_K_M : 4.58G, +0.1754 ppl @ Llama-3-8B</dd> 
<dt>17</dt> 
<dd>or Q5_K : alias for Q5_K_M</dd> 
<dt>16</dt> 
<dd>or Q5_K_S : 5.21G, +0.1049 ppl @ Llama-3-8B</dd> 
<dt>17</dt> 
<dd>or Q5_K_M : 5.33G, +0.0569 ppl @ Llama-3-8B</dd> 
<dt>18</dt> 
<dd>or Q6_K : 6.14G, +0.0217 ppl @ Llama-3-8B</dd> 
<dt>7</dt> 
<dd>or Q8_0 : 7.96G, +0.0026 ppl @ Llama-3-8B</dd> 
<dt>1</dt> 
<dd>or F16 : 14.00G, +0.0020 ppl @ Mistral-7B</dd> 
<dt>32</dt> 
<dd>or BF16 : 14.00G, <b>-0</b>.0050 ppl @ Mistral-7B</dd> 
<dt>0</dt> 
<dd>or F32 : 26.00G @ 7B</dd> 
<dt>COPY</dt> 
<dd>: only copy tensors, no quantizing</dd>
</dl>
