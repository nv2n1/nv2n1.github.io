---
title: "rte_pie_enqueue_nonempty(3)"
name: "rte_pie_enqueue_nonempty"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pie_enqueue_nonempty/"
description: "rte_pie.h"
---

<p>rte_pie.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_random.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_cycles.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pie_params struct rte_pie_config struct rte_pie</p><h3>Macros</h3><pre><code>#define RTE_DQ_THRESHOLD 16384
#define RTE_DQ_WEIGHT 0.25
#define RTE_ALPHA 0.125
#define RTE_BETA 1.25
#define RTE_RAND_MAX ~0LLU</code></pre><h3>Functions</h3><p>int rte_pie_rt_data_init (struct rte_pie *pie) Initialises run-time data. int rte_pie_config_init (struct rte_pie_config *pie_cfg, const uint16_t qdelay_ref, const uint16_t dp_update_interval, const uint16_t max_burst, const uint16_t tailq_th) Configures a single PIE configuration parameter structure. static int rte_pie_enqueue_empty (const struct rte_pie_config *pie_cfg, struct rte_pie *pie, uint32_t pkt_len) Decides packet enqueue when queue is empty. static void _calc_drop_probability (const struct rte_pie_config *pie_cfg, struct rte_pie *pie, uint64_t time) make a decision to drop or enqueue a packet based on probability criteria static int _rte_pie_drop (const struct rte_pie_config *pie_cfg, struct rte_pie *pie) make a decision to drop or enqueue a packet based on probability criteria static int rte_pie_enqueue_nonempty (const struct rte_pie_config *pie_cfg, struct rte_pie *pie, uint32_t pkt_len, const uint64_t time) Decides if new packet should be enqueued or dropped for non-empty queue. static int rte_pie_enqueue (const struct rte_pie_config *pie_cfg, struct rte_pie *pie, const unsigned int qlen, uint32_t pkt_len, const uint64_t time) Decides if new packet should be enqueued or dropped Updates run time data and gives verdict whether to enqueue or drop the packet. static void rte_pie_dequeue (struct rte_pie *pie, uint32_t pkt_len, uint64_t time) PIE rate estimation method Called on each packet departure.</p><h2>Detailed Description</h2>
<p>Proportional Integral controller Enhanced (PIE)</p>
<p>Definition in file <b>rte_pie.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_DQ_THRESHOLD 16384</h3>
<p>Queue length threshold (2^14) to start measurement cycle (bytes)</p>
<p>Definition at line <b>23</b> of file <b>rte_pie.h</b>.</p> <h3>#define RTE_DQ_WEIGHT 0.25</h3>
<p>Weight (RTE_DQ_THRESHOLD/2^16) to compute dequeue rate</p>
<p>Definition at line <b>26</b> of file <b>rte_pie.h</b>.</p> <h3>#define RTE_ALPHA 0.125</h3>
<p>Weights in drop probability calculations</p>
<p>Definition at line <b>27</b> of file <b>rte_pie.h</b>.</p> <h3>#define RTE_BETA 1.25</h3>
<p>Weights in drop probability calculations</p>
<p>Definition at line <b>28</b> of file <b>rte_pie.h</b>.</p> <h3>#define RTE_RAND_MAX ~0LLU</h3>
<p>Max value of the random number</p>
<p>Definition at line <b>29</b> of file <b>rte_pie.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_pie_rt_data_init (struct <b>rte_pie</b> * pie)</h3>
<p>Initialises run-time data.</p>
<p><b>Parameters</b></p>
<p><i>pie</i> [in,out] data pointer to PIE runtime data</p>
<p><b>Returns</b></p>
<p>Operation status</p>
<p><b>Return values</b></p>
<p><i>0</i> success
<br/>
<i>!0</i> error</p> <h3>int rte_pie_config_init (struct <b>rte_pie_config</b> * pie_cfg, const uint16_t qdelay_ref, const uint16_t dp_update_interval, const uint16_t max_burst, const uint16_t tailq_th)</h3>
<p>Configures a single PIE configuration parameter structure.</p>
<p><b>Parameters</b></p>
<p><i>pie_cfg</i> [in,out] config pointer to a PIE configuration parameter structure
<br/>
<i>qdelay_ref</i> [in] latency target(milliseconds)
<br/>
<i>dp_update_interval</i> [in] update interval for drop probability (milliseconds)
<br/>
<i>max_burst</i> [in] maximum burst allowance (milliseconds)
<br/>
<i>tailq_th</i> [in] tail drop threshold for the queue (number of packets)</p>
<p><b>Returns</b></p>
<p>Operation status</p>
<p><b>Return values</b></p>
<p><i>0</i> success
<br/>
<i>!0</i> error</p> <h3>int rte_pie_enqueue_empty (const struct <b>rte_pie_config</b> * pie_cfg, struct <b>rte_pie</b> * pie, uint32_t pkt_len) [static]</h3>
<p>Decides packet enqueue when queue is empty. Note: packet is never dropped in this particular case.</p>

<p><b>Parameters</b></p>
<p><i>pie_cfg</i> [in] config pointer to a PIE configuration parameter structure
<br/>
<i>pie</i> [in, out] data pointer to PIE runtime data
<br/>
<i>pkt_len</i> [in] packet length in bytes</p>
<p><b>Returns</b></p>
<p>Operation status</p>
<p><b>Return values</b></p>
<p><i>0</i> enqueue the packet
<br/>
<i>!0</i> drop the packet</p>
<p>If the queue has been idle for a while, turn off PIE and Reset counters</p>
<p>Definition at line <b>116</b> of file <b>rte_pie.h</b>.</p> <h3>void _calc_drop_probability (const struct <b>rte_pie_config</b> * pie_cfg, struct <b>rte_pie</b> * pie, uint64_t time) [static]</h3>
<p>make a decision to drop or enqueue a packet based on probability criteria</p>
<p><b>Parameters</b></p>
<p><i>pie_cfg</i> [in] config pointer to a PIE configuration parameter structure
<br/>
<i>pie</i> [in, out] data pointer to PIE runtime data
<br/>
<i>time</i> [in] current time (measured in cpu cycles)</p>
<p>Definition at line <b>147</b> of file <b>rte_pie.h</b>.</p> <h3>int _rte_pie_drop (const struct <b>rte_pie_config</b> * pie_cfg, struct <b>rte_pie</b> * pie) [inline], [static]</h3>
<p>make a decision to drop or enqueue a packet based on probability criteria</p>
<p><b>Parameters</b></p>
<p><i>pie_cfg</i> [in] config pointer to a PIE configuration parameter structure
<br/>
<i>pie</i> [in, out] data pointer to PIE runtime data</p>
<p><b>Returns</b></p>
<p>operation status</p>
<p><b>Return values</b></p>
<p><i>0</i> enqueue the packet
<br/>
<i>1</i> drop the packet</p>
<p>Definition at line <b>210</b> of file <b>rte_pie.h</b>.</p> <h3>int rte_pie_enqueue_nonempty (const struct <b>rte_pie_config</b> * pie_cfg, struct <b>rte_pie</b> * pie, uint32_t pkt_len, const uint64_t time) [inline], [static]</h3>
<p>Decides if new packet should be enqueued or dropped for non-empty queue.</p>
<p><b>Parameters</b></p>
<p><i>pie_cfg</i> [in] config pointer to a PIE configuration parameter structure
<br/>
<i>pie</i> [in,out] data pointer to PIE runtime data
<br/>
<i>pkt_len</i> [in] packet length in bytes
<br/>
<i>time</i> [in] current time (measured in cpu cycles)</p>
<p><b>Returns</b></p>
<p>Operation status</p>
<p><b>Return values</b></p>
<p><i>0</i> enqueue the packet
<br/>
<i>1</i> drop the packet based on max threshold criterion
<br/>
<i>2</i> drop the packet based on mark probability criterion</p>
<p>Definition at line <b>258</b> of file <b>rte_pie.h</b>.</p> <h3>int rte_pie_enqueue (const struct <b>rte_pie_config</b> * pie_cfg, struct <b>rte_pie</b> * pie, const unsigned int qlen, uint32_t pkt_len, const uint64_t time) [inline], [static]</h3>
<p>Decides if new packet should be enqueued or dropped Updates run time data and gives verdict whether to enqueue or drop the packet.</p>
<p><b>Parameters</b></p>
<p><i>pie_cfg</i> [in] config pointer to a PIE configuration parameter structure
<br/>
<i>pie</i> [in,out] data pointer to PIE runtime data
<br/>
<i>qlen</i> [in] queue length
<br/>
<i>pkt_len</i> [in] packet length in bytes
<br/>
<i>time</i> [in] current time stamp (measured in cpu cycles)</p>
<p><b>Returns</b></p>
<p>Operation status</p>
<p><b>Return values</b></p>
<p><i>0</i> enqueue the packet
<br/>
<i>1</i> drop the packet based on drop probability criteria</p>
<p>Definition at line <b>325</b> of file <b>rte_pie.h</b>.</p> <h3>void rte_pie_dequeue (struct <b>rte_pie</b> * pie, uint32_t pkt_len, uint64_t time) [inline], [static]</h3>
<p>PIE rate estimation method Called on each packet departure.</p>
<p><b>Parameters</b></p>
<p><i>pie</i> [in] data pointer to PIE runtime data
<br/>
<i>pkt_len</i> [in] packet length in bytes
<br/>
<i>time</i> [in] current time stamp in cpu cycles</p>
<p>Definition at line <b>349</b> of file <b>rte_pie.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
