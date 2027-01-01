---
title: "RTE_BBDEV_LDPC_INTERNAL_HARQ_MEMORY_OUT_ENABLE(3)"
name: "rte_bbdev_ldpc_internal_harq_memory_out_enable"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_ldpc_internal_harq_memory_out_enable/"
description: "rte_bbdev_op.h"
---

<p>rte_bbdev_op.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_mbuf.h&gt;
#include &lt;rte_memory.h&gt;
#include &lt;rte_mempool.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_bbdev_op_data struct rte_bbdev_op_dec_turbo_cb_params struct rte_bbdev_op_dec_ldpc_cb_params struct rte_bbdev_op_dec_turbo_tb_params struct rte_bbdev_op_dec_ldpc_tb_params struct rte_bbdev_op_turbo_dec struct rte_bbdev_op_ldpc_dec struct rte_bbdev_op_enc_turbo_cb_params struct rte_bbdev_op_enc_turbo_tb_params struct rte_bbdev_op_enc_ldpc_cb_params struct rte_bbdev_op_enc_ldpc_tb_params struct rte_bbdev_op_turbo_enc struct rte_bbdev_op_ldpc_enc struct rte_bbdev_op_fft struct rte_bbdev_op_mldts struct rte_bbdev_op_cap_turbo_dec struct rte_bbdev_op_cap_turbo_enc struct rte_bbdev_op_cap_ldpc_dec struct rte_bbdev_op_cap_ldpc_enc struct rte_bbdev_op_cap_fft struct rte_bbdev_op_cap_mld struct rte_bbdev_enc_op struct rte_bbdev_dec_op struct rte_bbdev_fft_op struct rte_bbdev_mldts_op struct rte_bbdev_op_cap</p><h3>Enumerations</h3><p>enum rte_bbdev_op_td_flag_bitmasks { RTE_BBDEV_TURBO_SUBBLOCK_DEINTERLEAVE = (1ULL &lt;&lt; 0), RTE_BBDEV_TURBO_CRC_TYPE_24B = (1ULL &lt;&lt; 1), RTE_BBDEV_TURBO_EQUALIZER = (1ULL &lt;&lt; 2), RTE_BBDEV_TURBO_SOFT_OUT_SATURATE = (1ULL &lt;&lt; 3), RTE_BBDEV_TURBO_HALF_ITERATION_EVEN = (1ULL &lt;&lt; 4), RTE_BBDEV_TURBO_CONTINUE_CRC_MATCH = (1ULL &lt;&lt; 5), RTE_BBDEV_TURBO_SOFT_OUTPUT = (1ULL &lt;&lt; 6), RTE_BBDEV_TURBO_EARLY_TERMINATION = (1ULL &lt;&lt; 7), RTE_BBDEV_TURBO_DEC_INTERRUPTS = (1ULL &lt;&lt; 9), RTE_BBDEV_TURBO_POS_LLR_1_BIT_IN = (1ULL &lt;&lt; 10), RTE_BBDEV_TURBO_NEG_LLR_1_BIT_IN = (1ULL &lt;&lt; 11), RTE_BBDEV_TURBO_POS_LLR_1_BIT_SOFT_OUT = (1ULL &lt;&lt; 12), RTE_BBDEV_TURBO_NEG_LLR_1_BIT_SOFT_OUT = (1ULL &lt;&lt; 13), RTE_BBDEV_TURBO_MAP_DEC = (1ULL &lt;&lt; 14), RTE_BBDEV_TURBO_DEC_SCATTER_GATHER = (1ULL &lt;&lt; 15), RTE_BBDEV_TURBO_DEC_TB_CRC_24B_KEEP = (1ULL &lt;&lt; 16), RTE_BBDEV_TURBO_DEC_CRC_24B_DROP = (1ULL &lt;&lt; 17) } enum rte_bbdev_op_te_flag_bitmasks { RTE_BBDEV_TURBO_RV_INDEX_BYPASS = (1ULL &lt;&lt; 0), RTE_BBDEV_TURBO_RATE_MATCH = (1ULL &lt;&lt; 1), RTE_BBDEV_TURBO_CRC_24B_ATTACH = (1ULL &lt;&lt; 2), RTE_BBDEV_TURBO_CRC_24A_ATTACH = (1ULL &lt;&lt; 3), RTE_BBDEV_TURBO_ENC_INTERRUPTS = (1ULL &lt;&lt; 4), RTE_BBDEV_TURBO_ENC_SCATTER_GATHER = (1ULL &lt;&lt; 5) } enum rte_bbdev_op_ldpcdec_flag_bitmasks { RTE_BBDEV_LDPC_CRC_TYPE_24A_CHECK = (1ULL &lt;&lt; 0), RTE_BBDEV_LDPC_CRC_TYPE_24B_CHECK = (1ULL &lt;&lt; 1), RTE_BBDEV_LDPC_CRC_TYPE_24B_DROP = (1ULL &lt;&lt; 2), RTE_BBDEV_LDPC_CRC_TYPE_16_CHECK = (1ULL &lt;&lt; 3), RTE_BBDEV_LDPC_DEINTERLEAVER_BYPASS = (1ULL &lt;&lt; 4), RTE_BBDEV_LDPC_HQ_COMBINE_IN_ENABLE = (1ULL &lt;&lt; 5), RTE_BBDEV_LDPC_HQ_COMBINE_OUT_ENABLE = (1ULL &lt;&lt; 6), RTE_BBDEV_LDPC_DECODE_BYPASS = (1ULL &lt;&lt; 7), RTE_BBDEV_LDPC_SOFT_OUT_ENABLE = (1ULL &lt;&lt; 8), RTE_BBDEV_LDPC_SOFT_OUT_RM_BYPASS = (1ULL &lt;&lt; 9), RTE_BBDEV_LDPC_SOFT_OUT_DEINTERLEAVER_BYPASS = (1ULL &lt;&lt; 10), RTE_BBDEV_LDPC_ITERATION_STOP_ENABLE = (1ULL &lt;&lt; 11), RTE_BBDEV_LDPC_DEC_INTERRUPTS = (1ULL &lt;&lt; 12), RTE_BBDEV_LDPC_DEC_SCATTER_GATHER = (1ULL &lt;&lt; 13), RTE_BBDEV_LDPC_HARQ_6BIT_COMPRESSION = (1ULL &lt;&lt; 14), RTE_BBDEV_LDPC_LLR_COMPRESSION = (1ULL &lt;&lt; 15), RTE_BBDEV_LDPC_INTERNAL_HARQ_MEMORY_IN_ENABLE = (1ULL &lt;&lt; 16), RTE_BBDEV_LDPC_INTERNAL_HARQ_MEMORY_OUT_ENABLE = (1ULL &lt;&lt; 17), RTE_BBDEV_LDPC_INTERNAL_HARQ_MEMORY_LOOPBACK = (1ULL &lt;&lt; 18), RTE_BBDEV_LDPC_INTERNAL_HARQ_MEMORY_FILLERS = (1ULL &lt;&lt; 19), RTE_BBDEV_LDPC_HARQ_4BIT_COMPRESSION = (1ULL &lt;&lt; 20) } enum rte_bbdev_op_ldpcenc_flag_bitmasks { RTE_BBDEV_LDPC_INTERLEAVER_BYPASS = (1ULL &lt;&lt; 0), RTE_BBDEV_LDPC_RATE_MATCH = (1ULL &lt;&lt; 1), RTE_BBDEV_LDPC_CRC_24A_ATTACH = (1ULL &lt;&lt; 2), RTE_BBDEV_LDPC_CRC_24B_ATTACH = (1ULL &lt;&lt; 3), RTE_BBDEV_LDPC_CRC_16_ATTACH = (1ULL &lt;&lt; 4), RTE_BBDEV_LDPC_ENC_INTERRUPTS = (1ULL &lt;&lt; 5), RTE_BBDEV_LDPC_ENC_SCATTER_GATHER = (1ULL &lt;&lt; 6), RTE_BBDEV_LDPC_ENC_CONCATENATION = (1ULL &lt;&lt; 7) } enum rte_bbdev_op_fft_flag_bitmasks { RTE_BBDEV_FFT_WINDOWING = (1ULL &lt;&lt; 0), RTE_BBDEV_FFT_CS_ADJUSTMENT = (1ULL &lt;&lt; 1), RTE_BBDEV_FFT_DFT_BYPASS = (1ULL &lt;&lt; 2), RTE_BBDEV_FFT_IDFT_BYPASS = (1ULL &lt;&lt; 3), RTE_BBDEV_FFT_WINDOWING_BYPASS = (1ULL &lt;&lt; 4), RTE_BBDEV_FFT_POWER_MEAS = (1ULL &lt;&lt; 5), RTE_BBDEV_FFT_FP16_INPUT = (1ULL &lt;&lt; 6), RTE_BBDEV_FFT_FP16_OUTPUT = (1ULL &lt;&lt; 7), RTE_BBDEV_FFT_TIMING_OFFSET_PER_CS = (1ULL &lt;&lt; 8), RTE_BBDEV_FFT_TIMING_ERROR = (1ULL &lt;&lt; 9), RTE_BBDEV_FFT_DEWINDOWING = (1ULL &lt;&lt; 10), RTE_BBDEV_FFT_FREQ_RESAMPLING = (1ULL &lt;&lt; 11) } enum rte_bbdev_op_mldts_flag_bitmasks { RTE_BBDEV_MLDTS_REP = (1ULL &lt;&lt; 0) } enum rte_bbdev_op_cb_mode { RTE_BBDEV_TRANSPORT_BLOCK = 0, RTE_BBDEV_CODE_BLOCK = 1 } enum rte_bbdev_op_type { RTE_BBDEV_OP_NONE, RTE_BBDEV_OP_TURBO_DEC, RTE_BBDEV_OP_TURBO_ENC, RTE_BBDEV_OP_LDPC_DEC, RTE_BBDEV_OP_LDPC_ENC, RTE_BBDEV_OP_FFT, RTE_BBDEV_OP_MLDTS } enum</p><h3>Functions</h3><pre><code>const char * rte_bbdev_op_type_str (enum rte_bbdev_op_type op_type)
struct rte_mempool * rte_bbdev_op_pool_create (const char *name, enum rte_bbdev_op_type type, unsigned int num_elements, unsigned int cache_size, int socket_id)
static int rte_bbdev_enc_op_alloc_bulk (struct rte_mempool *mempool, struct rte_bbdev_enc_op **ops, unsigned int num_ops)
static int rte_bbdev_dec_op_alloc_bulk (struct rte_mempool *mempool, struct rte_bbdev_dec_op **ops, unsigned int num_ops)
static int rte_bbdev_fft_op_alloc_bulk (struct rte_mempool *mempool, struct rte_bbdev_fft_op **ops, unsigned int num_ops)
static int rte_bbdev_mldts_op_alloc_bulk (struct rte_mempool *mempool, struct rte_bbdev_mldts_op **ops, uint16_t num_ops)
static void rte_bbdev_dec_op_free_bulk (struct rte_bbdev_dec_op **ops, unsigned int num_ops)
static void rte_bbdev_enc_op_free_bulk (struct rte_bbdev_enc_op **ops, unsigned int num_ops)
static void rte_bbdev_fft_op_free_bulk (struct rte_bbdev_fft_op **ops, unsigned int num_ops)
static void rte_bbdev_mldts_op_free_bulk (struct rte_bbdev_mldts_op **ops, unsigned int num_ops)</code></pre><h2>Detailed Description</h2>
<p>Defines wireless base band layer 1 operations and capabilities</p>
<p>Definition in file <b>rte_bbdev_op.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_bbdev_op_td_flag_bitmasks</b></h3>
<p>Flags for turbo decoder operation and capability structure</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BBDEV_TURBO_SUBBLOCK_DEINTERLEAVE </i></b></dt> 
<dd>If sub block de-interleaving is to be performed.</dd> 
<dt><b><i>RTE_BBDEV_TURBO_CRC_TYPE_24B </i></b></dt> 
<dd>To use CRC Type 24B (otherwise use CRC Type 24A).</dd> 
<dt><b><i>RTE_BBDEV_TURBO_EQUALIZER </i></b></dt> 
<dd>If turbo equalization is to be performed.</dd> 
<dt><b><i>RTE_BBDEV_TURBO_SOFT_OUT_SATURATE </i></b></dt> 
<dd>If set, saturate soft output to +/-127</dd> 
<dt><b><i>RTE_BBDEV_TURBO_HALF_ITERATION_EVEN </i></b></dt> 
<dd>Set to 1 to start iteration from even, else odd; one iteration = max_iteration + 0.5</dd> 
<dt><b><i>RTE_BBDEV_TURBO_CONTINUE_CRC_MATCH </i></b></dt> 
<dd>If 0, TD stops after CRC matches; else if 1, runs to end of next odd iteration after CRC matches</dd> 
<dt><b><i>RTE_BBDEV_TURBO_SOFT_OUTPUT </i></b></dt> 
<dd>Set if soft output is required to be output</dd> 
<dt><b><i>RTE_BBDEV_TURBO_EARLY_TERMINATION </i></b></dt> 
<dd>Set to enable early termination mode</dd> 
<dt><b><i>RTE_BBDEV_TURBO_DEC_INTERRUPTS </i></b></dt> 
<dd>Set if a device supports decoder dequeue interrupts</dd> 
<dt><b><i>RTE_BBDEV_TURBO_POS_LLR_1_BIT_IN </i></b></dt> 
<dd>Set if positive LLR encoded input is supported. Positive LLR value represents the level of confidence for bit '1', and vice versa for bit '0'. This is mutually exclusive with RTE_BBDEV_TURBO_NEG_LLR_1_BIT_IN when used to formalize the input data format.</dd> 
<dt><b><i>RTE_BBDEV_TURBO_NEG_LLR_1_BIT_IN </i></b></dt> 
<dd>Set if negative LLR encoded input is supported. Negative LLR value represents the level of confidence for bit '1', and vice versa for bit '0'. This is mutually exclusive with RTE_BBDEV_TURBO_POS_LLR_1_BIT_IN when used to formalize the input data format.</dd> 
<dt><b><i>RTE_BBDEV_TURBO_POS_LLR_1_BIT_SOFT_OUT </i></b></dt> 
<dd>Set if positive LLR soft output is supported. Positive LLR value represents the level of confidence for bit '1', and vice versa for bit '0'. This is mutually exclusive with RTE_BBDEV_TURBO_NEG_LLR_1_BIT_SOFT_OUT when used to formalize the input data format.</dd> 
<dt><b><i>RTE_BBDEV_TURBO_NEG_LLR_1_BIT_SOFT_OUT </i></b></dt> 
<dd>Set if negative LLR soft output is supported. Negative LLR value represents the level of confidence for bit '1', and vice versa for bit '0'. This is mutually exclusive with RTE_BBDEV_TURBO_POS_LLR_1_BIT_SOFT_OUT when used to formalize the input data format.</dd> 
<dt><b><i>RTE_BBDEV_TURBO_MAP_DEC </i></b></dt> 
<dd>Set if driver supports flexible parallel MAP engine decoding. If not supported, num_maps (number of MAP engines) argument is unusable.</dd> 
<dt><b><i>RTE_BBDEV_TURBO_DEC_SCATTER_GATHER </i></b></dt> 
<dd>Set if a device supports scatter-gather functionality</dd> 
<dt><b><i>RTE_BBDEV_TURBO_DEC_TB_CRC_24B_KEEP </i></b></dt> 
<dd>Set to keep CRC24B bits appended while decoding. Only usable when decoding Transport Block mode.</dd> 
<dt><b><i>RTE_BBDEV_TURBO_DEC_CRC_24B_DROP </i></b></dt> 
<dd>Set to drop CRC24B bits not to be appended while decoding.</dd>
</dl>
<p>Definition at line <b>67</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>enum <b>rte_bbdev_op_te_flag_bitmasks</b></h3>
<p>Flags for turbo encoder operation and capability structure</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BBDEV_TURBO_RV_INDEX_BYPASS </i></b></dt> 
<dd>Ignore rv_index and set K0 = 0</dd> 
<dt><b><i>RTE_BBDEV_TURBO_RATE_MATCH </i></b></dt> 
<dd>If rate matching is to be performed</dd> 
<dt><b><i>RTE_BBDEV_TURBO_CRC_24B_ATTACH </i></b></dt> 
<dd>This bit must be set to enable CRC-24B generation</dd> 
<dt><b><i>RTE_BBDEV_TURBO_CRC_24A_ATTACH </i></b></dt> 
<dd>This bit must be set to enable CRC-24A generation</dd> 
<dt><b><i>RTE_BBDEV_TURBO_ENC_INTERRUPTS </i></b></dt> 
<dd>Set if a device supports encoder dequeue interrupts</dd> 
<dt><b><i>RTE_BBDEV_TURBO_ENC_SCATTER_GATHER </i></b></dt> 
<dd>Set if a device supports scatter-gather functionality</dd>
</dl>
<p>Definition at line <b>137</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>enum <b>rte_bbdev_op_ldpcdec_flag_bitmasks</b></h3>
<p>Flags for LDPC decoder operation and capability structure</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BBDEV_LDPC_CRC_TYPE_24A_CHECK </i></b></dt> 
<dd>Set for transport block CRC-24A checking</dd> 
<dt><b><i>RTE_BBDEV_LDPC_CRC_TYPE_24B_CHECK </i></b></dt> 
<dd>Set for code block CRC-24B checking</dd> 
<dt><b><i>RTE_BBDEV_LDPC_CRC_TYPE_24B_DROP </i></b></dt> 
<dd>Set to drop the last CRC bits decoding output</dd> 
<dt><b><i>RTE_BBDEV_LDPC_CRC_TYPE_16_CHECK </i></b></dt> 
<dd>Set for transport block CRC-16 checking</dd> 
<dt><b><i>RTE_BBDEV_LDPC_DEINTERLEAVER_BYPASS </i></b></dt> 
<dd>Set for bit-level de-interleaver bypass on Rx stream.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_HQ_COMBINE_IN_ENABLE </i></b></dt> 
<dd>Set for HARQ combined input stream enable.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_HQ_COMBINE_OUT_ENABLE </i></b></dt> 
<dd>Set for HARQ combined output stream enable.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_DECODE_BYPASS </i></b></dt> 
<dd>Set for LDPC decoder bypass. RTE_BBDEV_LDPC_HQ_COMBINE_OUT_ENABLE must be set.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_SOFT_OUT_ENABLE </i></b></dt> 
<dd>Set for soft-output stream enable</dd> 
<dt><b><i>RTE_BBDEV_LDPC_SOFT_OUT_RM_BYPASS </i></b></dt> 
<dd>Set for Rate-Matching bypass on soft-out stream.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_SOFT_OUT_DEINTERLEAVER_BYPASS </i></b></dt> 
<dd>Set for bit-level de-interleaver bypass on soft-output stream.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_ITERATION_STOP_ENABLE </i></b></dt> 
<dd>Set for iteration stopping on successful decode condition i.e. a successful syndrome check.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_DEC_INTERRUPTS </i></b></dt> 
<dd>Set if a device supports decoder dequeue interrupts.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_DEC_SCATTER_GATHER </i></b></dt> 
<dd>Set if a device supports scatter-gather functionality.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_HARQ_6BIT_COMPRESSION </i></b></dt> 
<dd>Set if a device supports input/output HARQ compression.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_LLR_COMPRESSION </i></b></dt> 
<dd>Set if a device supports input LLR compression.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_INTERNAL_HARQ_MEMORY_IN_ENABLE </i></b></dt> 
<dd>Set if a device supports HARQ input from device's internal memory.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_INTERNAL_HARQ_MEMORY_OUT_ENABLE </i></b></dt> 
<dd>Set if a device supports HARQ output to device's internal memory.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_INTERNAL_HARQ_MEMORY_LOOPBACK </i></b></dt> 
<dd>Set if a device supports loop-back access to HARQ internal memory. Intended for troubleshooting.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_INTERNAL_HARQ_MEMORY_FILLERS </i></b></dt> 
<dd>Set if a device includes LLR filler bits in the circular buffer for HARQ memory. If not set, it is assumed the filler bits are not in HARQ memory and handled directly by the LDPC decoder.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_HARQ_4BIT_COMPRESSION </i></b></dt> 
<dd>Set if a device supports input/output HARQ 4bits compression.</dd>
</dl>
<p>Definition at line <b>153</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>enum <b>rte_bbdev_op_ldpcenc_flag_bitmasks</b></h3>
<p>Flags for LDPC encoder operation and capability structure</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BBDEV_LDPC_INTERLEAVER_BYPASS </i></b></dt> 
<dd>Set for bit-level interleaver bypass on output stream.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_RATE_MATCH </i></b></dt> 
<dd>If rate matching is to be performed</dd> 
<dt><b><i>RTE_BBDEV_LDPC_CRC_24A_ATTACH </i></b></dt> 
<dd>Set for transport block CRC-24A attach</dd> 
<dt><b><i>RTE_BBDEV_LDPC_CRC_24B_ATTACH </i></b></dt> 
<dd>Set for code block CRC-24B attach</dd> 
<dt><b><i>RTE_BBDEV_LDPC_CRC_16_ATTACH </i></b></dt> 
<dd>Set for code block CRC-16 attach</dd> 
<dt><b><i>RTE_BBDEV_LDPC_ENC_INTERRUPTS </i></b></dt> 
<dd>Set if a device supports encoder dequeue interrupts.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_ENC_SCATTER_GATHER </i></b></dt> 
<dd>Set if a device supports scatter-gather functionality.</dd> 
<dt><b><i>RTE_BBDEV_LDPC_ENC_CONCATENATION </i></b></dt> 
<dd>Set if a device supports concatenation of non byte aligned output</dd>
</dl>
<p>Definition at line <b>212</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>enum <b>rte_bbdev_op_fft_flag_bitmasks</b></h3>
<p>Flags for FFT operation and capability structure.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BBDEV_FFT_WINDOWING </i></b></dt> 
<dd>Flexible windowing capability.</dd> 
<dt><b><i>RTE_BBDEV_FFT_CS_ADJUSTMENT </i></b></dt> 
<dd>Flexible adjustment of Cyclic Shift time offset.</dd> 
<dt><b><i>RTE_BBDEV_FFT_DFT_BYPASS </i></b></dt> 
<dd>Set for bypass the DFT and get directly into iDFT input.</dd> 
<dt><b><i>RTE_BBDEV_FFT_IDFT_BYPASS </i></b></dt> 
<dd>Set for bypass the IDFT and get directly the DFT output.</dd> 
<dt><b><i>RTE_BBDEV_FFT_WINDOWING_BYPASS </i></b></dt> 
<dd>Set for bypass time domain windowing.</dd> 
<dt><b><i>RTE_BBDEV_FFT_POWER_MEAS </i></b></dt> 
<dd>Set for optional power measurement on DFT output.</dd> 
<dt><b><i>RTE_BBDEV_FFT_FP16_INPUT </i></b></dt> 
<dd>Set if the input data used FP16 format.</dd> 
<dt><b><i>RTE_BBDEV_FFT_FP16_OUTPUT </i></b></dt> 
<dd>Set if the output data uses FP16 format.</dd> 
<dt><b><i>RTE_BBDEV_FFT_TIMING_OFFSET_PER_CS </i></b></dt> 
<dd>Flexible adjustment of Timing offset adjustment per CS.</dd> 
<dt><b><i>RTE_BBDEV_FFT_TIMING_ERROR </i></b></dt> 
<dd>Flexible adjustment of Timing error correction per CS.</dd> 
<dt><b><i>RTE_BBDEV_FFT_DEWINDOWING </i></b></dt> 
<dd>Set for optional frequency domain dewindowing.</dd> 
<dt><b><i>RTE_BBDEV_FFT_FREQ_RESAMPLING </i></b></dt> 
<dd>Flexible adjustment of frequency resampling mode.</dd>
</dl>
<p>Definition at line <b>232</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>enum <b>rte_bbdev_op_mldts_flag_bitmasks</b></h3>
<p>Flags for MLDTS operation and capability structure</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BBDEV_MLDTS_REP </i></b></dt> 
<dd>Set if the device supports C/R repetition options.</dd>
</dl>
<p>Definition at line <b>260</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>enum <b>rte_bbdev_op_cb_mode</b></h3>
<p>Flags for the Code Block/Transport block mode</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BBDEV_TRANSPORT_BLOCK </i></b></dt> 
<dd>One operation is one or fraction of one transport block</dd> 
<dt><b><i>RTE_BBDEV_CODE_BLOCK </i></b></dt> 
<dd>One operation is one code block mode</dd>
</dl>
<p>Definition at line <b>266</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>enum <b>rte_bbdev_op_type</b></h3>
<p>Different operation types supported by the device. The related macro RTE_BBDEV_OP_TYPE_SIZE_MAX can be used as an absolute maximum for notably sizing array while allowing for future enumeration insertion.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BBDEV_OP_NONE </i></b></dt> 
<dd>Dummy operation that does nothing</dd> 
<dt><b><i>RTE_BBDEV_OP_TURBO_DEC </i></b></dt> 
<dd>Turbo decode</dd> 
<dt><b><i>RTE_BBDEV_OP_TURBO_ENC </i></b></dt> 
<dd>Turbo encode</dd> 
<dt><b><i>RTE_BBDEV_OP_LDPC_DEC </i></b></dt> 
<dd>LDPC decode</dd> 
<dt><b><i>RTE_BBDEV_OP_LDPC_ENC </i></b></dt> 
<dd>LDPC encode</dd> 
<dt><b><i>RTE_BBDEV_OP_FFT </i></b></dt> 
<dd>FFT</dd> 
<dt><b><i>RTE_BBDEV_OP_MLDTS </i></b></dt> 
<dd>MLD-TS</dd>
</dl>
<p>Definition at line <b>930</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>anonymous enum</h3>
<p>Bit indexes of possible errors reported through status field</p>
<p>Definition at line <b>942</b> of file <b>rte_bbdev_op.h</b>.</p> <h2>Function Documentation</h2> <h3>const char * rte_bbdev_op_type_str (enum <b>rte_bbdev_op_type</b> op_type)</h3>
<p>Converts queue operation type from enum to string</p>

<p><b>Parameters</b></p>
<p><i>op_type</i> Operation type as enum</p>
<p><b>Returns</b></p>
<p>Operation type as string or NULL if op_type is invalid</p> <h3>struct <b>rte_mempool</b> * rte_bbdev_op_pool_create (const char * name, enum <b>rte_bbdev_op_type</b> type, unsigned int num_elements, unsigned int cache_size, int socket_id)</h3>
<p>Creates a bbdev operation mempool</p>

<p><b>Parameters</b></p>
<p><i>name</i> Pool name.
<br/>
<i>type</i> Operation type, use RTE_BBDEV_OP_NONE for a pool which supports all operation types.
<br/>
<i>num_elements</i> Number of elements in the pool.
<br/>
<i>cache_size</i> Number of elements to cache on an lcore, see <b>rte_mempool_create()</b> for further details about cache size.
<br/>
<i>socket_id</i> Socket to allocate memory on.</p>
<p><b>Returns</b></p> <ul> <li>Pointer to a mempool on success,</li> <li>NULL pointer on failure.</li>
</ul> <h3>int rte_bbdev_enc_op_alloc_bulk (struct <b>rte_mempool</b> * mempool, struct <b>rte_bbdev_enc_op</b> ** ops, unsigned int num_ops) [inline], [static]</h3>
<p>Bulk allocate encode operations from a mempool with parameter defaults reset.</p>

<p><b>Parameters</b></p>
<p><i>mempool</i> Operation mempool, created by <b>rte_bbdev_op_pool_create()</b>.
<br/>
<i>ops</i> Output array to place allocated operations
<br/>
<i>num_ops</i> Number of operations to allocate</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>EINVAL if invalid mempool is provided</li>
</ul> <p>Definition at line <b>1076</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>int rte_bbdev_dec_op_alloc_bulk (struct <b>rte_mempool</b> * mempool, struct <b>rte_bbdev_dec_op</b> ** ops, unsigned int num_ops) [inline], [static]</h3>
<p>Bulk allocate decode operations from a mempool with parameter defaults reset.</p>

<p><b>Parameters</b></p>
<p><i>mempool</i> Operation mempool, created by <b>rte_bbdev_op_pool_create()</b>.
<br/>
<i>ops</i> Output array to place allocated operations
<br/>
<i>num_ops</i> Number of operations to allocate</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>EINVAL if invalid mempool is provided</li>
</ul> <p>Definition at line <b>1107</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>int rte_bbdev_fft_op_alloc_bulk (struct <b>rte_mempool</b> * mempool, struct <b>rte_bbdev_fft_op</b> ** ops, unsigned int num_ops) [inline], [static]</h3>
<p>Bulk allocate FFT operations from a mempool with default parameters.</p>

<p><b>Parameters</b></p>
<p><i>mempool</i> Operation mempool, created by <i>rte_bbdev_op_pool_create</i>.
<br/>
<i>ops</i> Output array to place allocated operations.
<br/>
<i>num_ops</i> Number of operations to allocate.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>EINVAL if invalid mempool is provided.</li>
</ul> <p>Definition at line <b>1138</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>int rte_bbdev_mldts_op_alloc_bulk (struct <b>rte_mempool</b> * mempool, struct <b>rte_bbdev_mldts_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Bulk allocate MLD operations from a mempool with parameter defaults reset.</p>

<p><b>Parameters</b></p>
<p><i>mempool</i> Operation mempool, created by <i>rte_bbdev_op_pool_create</i>.
<br/>
<i>ops</i> Output array to place allocated operations.
<br/>
<i>num_ops</i> Number of operations to allocate.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>EINVAL if invalid mempool is provided.</li>
</ul> <p>Definition at line <b>1167</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>void rte_bbdev_dec_op_free_bulk (struct <b>rte_bbdev_dec_op</b> ** ops, unsigned int num_ops) [inline], [static]</h3>
<p>Free decode operation structures that were allocated by <b>rte_bbdev_dec_op_alloc_bulk()</b>. All structures must belong to the same mempool.</p>

<p><b>Parameters</b></p>
<p><i>ops</i> Operation structures
<br/>
<i>num_ops</i> Number of structures</p>
<p>Definition at line <b>1192</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>void rte_bbdev_enc_op_free_bulk (struct <b>rte_bbdev_enc_op</b> ** ops, unsigned int num_ops) [inline], [static]</h3>
<p>Free encode operation structures that were allocated by <b>rte_bbdev_enc_op_alloc_bulk()</b>. All structures must belong to the same mempool.</p>

<p><b>Parameters</b></p>
<p><i>ops</i> Operation structures
<br/>
<i>num_ops</i> Number of structures</p>
<p>Definition at line <b>1209</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>void rte_bbdev_fft_op_free_bulk (struct <b>rte_bbdev_fft_op</b> ** ops, unsigned int num_ops) [inline], [static]</h3>
<p>Free encode operation structures that were allocated by <i>rte_bbdev_fft_op_alloc_bulk</i>. All structures must belong to the same mempool.</p>

<p><b>Parameters</b></p>
<p><i>ops</i> Operation structures.
<br/>
<i>num_ops</i> Number of structures.</p>
<p>Definition at line <b>1226</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>void rte_bbdev_mldts_op_free_bulk (struct <b>rte_bbdev_mldts_op</b> ** ops, unsigned int num_ops) [inline], [static]</h3>
<p>Free encode operation structures that were allocated by <b>rte_bbdev_mldts_op_alloc_bulk()</b>. All structures must belong to the same mempool.</p>

<p><b>Parameters</b></p>
<p><i>ops</i> Operation structures
<br/>
<i>num_ops</i> Number of structures</p>
<p>Definition at line <b>1243</b> of file <b>rte_bbdev_op.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
