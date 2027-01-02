---
title: "rte_red_mark_queue_empty(3)"
name: "rte_red_mark_queue_empty"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_red_mark_queue_empty/"
description: "rte_red.h"
---

<p>rte_red.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;limits.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_cycles.h&gt;
#include &lt;rte_branch_prediction.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_red_params struct rte_red_config struct rte_red</p><h3>Macros</h3><pre><code>#define RTE_RED_SCALING 10
#define RTE_RED_S (1 &lt;&lt; 22)
#define RTE_RED_MAX_TH_MAX 1023
#define RTE_RED_WQ_LOG2_MIN 1
#define RTE_RED_WQ_LOG2_MAX 12
#define RTE_RED_MAXP_INV_MIN 1
#define RTE_RED_MAXP_INV_MAX 255
#define RTE_RED_2POW16 (1&lt;&lt;16)</code></pre><h3>Functions</h3><p>int rte_red_rt_data_init (struct rte_red *red) Initialises run-time data. int rte_red_config_init (struct rte_red_config *red_cfg, const uint16_t wq_log2, const uint16_t min_th, const uint16_t max_th, const uint16_t maxp_inv) Configures a single RED configuration parameter structure. static uint32_t rte_fast_rand (void) Generate random number for RED. static uint16_t __rte_red_calc_qempty_factor (uint8_t wq_log2, uint16_t m) calculate factor to scale average queue size when queue becomes empty static int rte_red_enqueue_empty (const struct rte_red_config *red_cfg, struct rte_red *red, const uint64_t time) Updates queue average in condition when queue is empty. static int __rte_red_drop (const struct rte_red_config *red_cfg, struct rte_red *red) make a decision to drop or enqueue a packet based on mark probability criteria static int rte_red_enqueue_nonempty (const struct rte_red_config *red_cfg, struct rte_red *red, const unsigned q) Decides if new packet should be enqueued or dropped in queue non-empty case. static int rte_red_enqueue (const struct rte_red_config *red_cfg, struct rte_red *red, const unsigned q, const uint64_t time) Decides if new packet should be enqueued or dropped Updates run time data based on new queue size value. Based on new queue average and RED configuration parameters gives verdict whether to enqueue or drop the packet. static void rte_red_mark_queue_empty (struct rte_red *red, const uint64_t time) Callback to records time that queue became empty.</p><h3>Variables</h3><p>uint32_t rte_red_rand_val</p><h2>Detailed Description</h2>
<p>RTE Random Early Detection (RED)</p>
<p>Definition in file <b>rte_red.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_RED_SCALING 10</h3>
<p>Fraction size for fixed-point</p>
<p>Definition at line <b>23</b> of file <b>rte_red.h</b>.</p> <h3>#define RTE_RED_S (1 &lt;&lt; 22)</h3>
<p>Packet size multiplied by number of leaf queues</p>
<p>Definition at line <b>24</b> of file <b>rte_red.h</b>.</p> <h3>#define RTE_RED_MAX_TH_MAX 1023</h3>
<p>Max threshold limit in fixed point format</p>
<p>Definition at line <b>25</b> of file <b>rte_red.h</b>.</p> <h3>#define RTE_RED_WQ_LOG2_MIN 1</h3>
<p>Min inverse filter weight value</p>
<p>Definition at line <b>26</b> of file <b>rte_red.h</b>.</p> <h3>#define RTE_RED_WQ_LOG2_MAX 12</h3>
<p>Max inverse filter weight value</p>
<p>Definition at line <b>27</b> of file <b>rte_red.h</b>.</p> <h3>#define RTE_RED_MAXP_INV_MIN 1</h3>
<p>Min inverse mark probability value</p>
<p>Definition at line <b>28</b> of file <b>rte_red.h</b>.</p> <h3>#define RTE_RED_MAXP_INV_MAX 255</h3>
<p>Max inverse mark probability value</p>
<p>Definition at line <b>29</b> of file <b>rte_red.h</b>.</p> <h3>#define RTE_RED_2POW16 (1&lt;&lt;16)</h3>
<p>2 power 16</p>
<p>Definition at line <b>30</b> of file <b>rte_red.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_red_rt_data_init (struct <b>rte_red</b> * red)</h3>
<p>Initialises run-time data.</p>
<p><b>Parameters</b></p>
<p><i>red</i> [in,out] data pointer to RED runtime data</p>
<p><b>Returns</b></p>
<p>Operation status</p>
<p><b>Return values</b></p>
<p><i>0</i> success
<br/>
<i>!0</i> error</p> <h3>int rte_red_config_init (struct <b>rte_red_config</b> * red_cfg, const uint16_t wq_log2, const uint16_t min_th, const uint16_t max_th, const uint16_t maxp_inv)</h3>
<p>Configures a single RED configuration parameter structure.</p>
<p><b>Parameters</b></p>
<p><i>red_cfg</i> [in,out] config pointer to a RED configuration parameter structure
<br/>
<i>wq_log2</i> [in] log2 of the filter weight, valid range is: RTE_RED_WQ_LOG2_MIN &lt;= wq_log2 &lt;= RTE_RED_WQ_LOG2_MAX
<br/>
<i>min_th</i> [in] queue minimum threshold in number of packets
<br/>
<i>max_th</i> [in] queue maximum threshold in number of packets
<br/>
<i>maxp_inv</i> [in] inverse maximum mark probability</p>
<p><b>Returns</b></p>
<p>Operation status</p>
<p><b>Return values</b></p>
<p><i>0</i> success
<br/>
<i>!0</i> error</p> <h3>uint32_t rte_fast_rand (void ) [inline], [static]</h3>
<p>Generate random number for RED. Implementation based on: http://software.intel.com/en-us/articles/fast-random-number-generator-on-the-intel-pentiumr-4-processor/</p>

<p>10 bit shift has been found through empirical tests (was 16).</p>

<p><b>Returns</b></p>
<p>Random number between 0 and (2^22 - 1)</p>
<p>Definition at line <b>116</b> of file <b>rte_red.h</b>.</p> <h3>uint16_t __rte_red_calc_qempty_factor (uint8_t wq_log2, uint16_t m) [inline], [static]</h3>
<p>calculate factor to scale average queue size when queue becomes empty</p>
<p><b>Parameters</b></p>
<p><i>wq_log2</i> [in] where EWMA filter weight wq = 1/(2 ^ wq_log2)
<br/>
<i>m</i> [in] exponent in the computed value (1 - wq) ^ m</p>
<p><b>Returns</b></p>
<p>computed value</p>
<p><b>Return values</b></p>
<p><i>((1</i> - wq) ^ m) scaled in fixed-point format</p>
<p>Basic math tells us that: a^b = 2^(b * log2(a) )</p>

<p>in our case: a = (1-Wq) b = m Wq = 1/ (2^log2n)</p>

<p>So we are computing this equation: factor = 2 ^ ( m * log2(1-Wq))</p>

<p>First we are computing: n = m * log2(1-Wq)</p>

<p>To avoid dealing with signed numbers log2 values are positive but they should be negative because (1-Wq) is always &lt; 1. Contents of log2 table values are also scaled for precision.</p>

<p>The tricky part is computing 2^n, for this I split n into integer part and fraction part. f - is fraction part of n n - is integer part of original n</p>

<p>Now using basic math we compute 2^n: 2^(f+n) = 2^f * 2^n 2^f - we use lookup table 2^n - can be replaced with bit shift right operations</p>
<p>Definition at line <b>133</b> of file <b>rte_red.h</b>.</p> <h3>int rte_red_enqueue_empty (const struct <b>rte_red_config</b> * red_cfg, struct <b>rte_red</b> * red, const uint64_t time) [inline], [static]</h3>
<p>Updates queue average in condition when queue is empty. Note: packet is never dropped in this particular case.</p>

<p><b>Parameters</b></p>
<p><i>red_cfg</i> [in] config pointer to a RED configuration parameter structure
<br/>
<i>red</i> [in,out] data pointer to RED runtime data
<br/>
<i>time</i> [in] current time stamp</p>
<p><b>Returns</b></p>
<p>Operation status</p>
<p><b>Return values</b></p>
<p><i>0</i> enqueue the packet
<br/>
<i>1</i> drop the packet based on max threshold criterion
<br/>
<i>2</i> drop the packet based on mark probability criterion</p>
<p>We compute avg but we don't compare avg against min_th or max_th, nor calculate drop probability</p>

<p>m is the number of packets that might have arrived while the queue was empty. In this case we have time stamps provided by scheduler in byte units (bytes transmitted on network port). Such time stamp translates into time units as port speed is fixed but such approach simplifies the code.</p>

<p>Check that m will fit into 16-bit unsigned integer</p>
<p>Definition at line <b>203</b> of file <b>rte_red.h</b>.</p> <h3>int __rte_red_drop (const struct <b>rte_red_config</b> * red_cfg, struct <b>rte_red</b> * red) [inline], [static]</h3>
<p>make a decision to drop or enqueue a packet based on mark probability criteria Drop probability (Sally Floyd and Van Jacobson):</p>

<p>pb = (1 / maxp_inv) * (avg - min_th) / (max_th - min_th) pa = pb / (2 - count * pb)</p>

<pre>           (1 / maxp_inv) * (avg - min_th)
          ---------------------------------
                   max_th - min_th</pre>
<p> <br/> pa = ----------------------------------------------- count * (1 / maxp_inv) * (avg - min_th) 2 - ----------------------------------------- max_th - min_th</p>

<pre>                            avg - min_th</pre>
<p> <br/> pa = ----------------------------------------------------------- 2 * (max_th - min_th) * maxp_inv - count * (avg - min_th)</p>

<p>We define pa_const as: pa_const = 2 * (max_th - min_th) * maxp_inv. Then:</p>

<pre>               avg - min_th</pre>
<p> <br/> pa = ----------------------------------- pa_const - count * (avg - min_th)</p>

<p><b>Parameters</b></p>
<p><i>red_cfg</i> [in] config pointer to structure defining RED parameters
<br/>
<i>red</i> [in,out] data pointer to RED runtime data</p>
<p><b>Returns</b></p>
<p>operation status</p>
<p><b>Return values</b></p>
<p><i>0</i> enqueue the packet
<br/>
<i>1</i> drop the packet</p>
<p>Definition at line <b>281</b> of file <b>rte_red.h</b>.</p> <h3>int rte_red_enqueue_nonempty (const struct <b>rte_red_config</b> * red_cfg, struct <b>rte_red</b> * red, const unsigned q) [inline], [static]</h3>
<p>Decides if new packet should be enqueued or dropped in queue non-empty case.</p>
<p><b>Parameters</b></p>
<p><i>red_cfg</i> [in] config pointer to a RED configuration parameter structure
<br/>
<i>red</i> [in,out] data pointer to RED runtime data
<br/>
<i>q</i> [in] current queue size (measured in packets)</p>
<p><b>Returns</b></p>
<p>Operation status</p>
<p><b>Return values</b></p>
<p><i>0</i> enqueue the packet
<br/>
<i>1</i> drop the packet based on max threshold criterion
<br/>
<i>2</i> drop the packet based on mark probability criterion</p>
<p>EWMA filter (Sally Floyd and Van Jacobson): avg = (1 - wq) * avg + wq * q avg = avg + q * wq - avg * wq</p>

<p>We select: wq = 2^(-n). Let scaled version of avg be: avg_s = avg * 2^(N+n). We get: avg_s = avg_s + q * 2^N - avg_s * 2^(-n)</p>

<p>By using shift left/right operations, we get: avg_s = avg_s + (q &lt;&lt; N) - (avg_s &gt;&gt; n) avg_s += (q &lt;&lt; N) - (avg_s &gt;&gt; n)</p>
<p>Definition at line <b>320</b> of file <b>rte_red.h</b>.</p> <h3>int rte_red_enqueue (const struct <b>rte_red_config</b> * red_cfg, struct <b>rte_red</b> * red, const unsigned q, const uint64_t time) [inline], [static]</h3>
<p>Decides if new packet should be enqueued or dropped Updates run time data based on new queue size value. Based on new queue average and RED configuration parameters gives verdict whether to enqueue or drop the packet.</p>
<p><b>Parameters</b></p>
<p><i>red_cfg</i> [in] config pointer to a RED configuration parameter structure
<br/>
<i>red</i> [in,out] data pointer to RED runtime data
<br/>
<i>q</i> [in] updated queue size in packets
<br/>
<i>time</i> [in] current time stamp</p>
<p><b>Returns</b></p>
<p>Operation status</p>
<p><b>Return values</b></p>
<p><i>0</i> enqueue the packet
<br/>
<i>1</i> drop the packet based on max threshold criteria
<br/>
<i>2</i> drop the packet based on mark probability criteria</p>
<p>Definition at line <b>382</b> of file <b>rte_red.h</b>.</p> <h3>void rte_red_mark_queue_empty (struct <b>rte_red</b> * red, const uint64_t time) [inline], [static]</h3>
<p>Callback to records time that queue became empty.</p>
<p><b>Parameters</b></p>
<p><i>red</i> [in,out] data pointer to RED runtime data
<br/>
<i>time</i> [in] current time stamp</p>
<p>Definition at line <b>404</b> of file <b>rte_red.h</b>.</p> <h2>Variable Documentation</h2> <h3>uint32_t rte_red_rand_val [extern]</h3>
<p>Externs</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
