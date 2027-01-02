---
title: "rte_latency_stats_flow_type_fn(3)"
name: "rte_latency_stats_flow_type_fn"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_latency_stats_flow_type_fn/"
description: "rte_latencystats.h"
---

<p>rte_latencystats.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_metrics.h&gt;
#include &lt;rte_mbuf.h&gt;</code></pre><h3>Typedefs</h3><pre><code>typedef uint16_t(* rte_latency_stats_flow_type_fn) (struct rte_mbuf *pkt, void *user_param)</code></pre><h3>Functions</h3><pre><code>int rte_latencystats_init (uint64_t samp_intvl, rte_latency_stats_flow_type_fn user_cb)
int32_t rte_latencystats_update (void)
int rte_latencystats_uninit (void)
int rte_latencystats_get_names (struct rte_metric_name *names, uint16_t size)
int rte_latencystats_get (struct rte_metric_value *values, uint16_t size)</code></pre><h2>Detailed Description</h2>
<p>RTE latency stats</p>

<p>library to provide application and flow based latency stats.</p>
<p>Definition in file <b>rte_latencystats.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint16_t(* rte_latency_stats_flow_type_fn) (struct <b>rte_mbuf</b> *pkt, void *user_param)</h3>
<p>Note: This function pointer is for future flow based latency stats implementation.</p>

<p>Function type used for identifying flow types of a Rx packet.</p>

<p>The callback function is called on Rx for each packet. This function is used for flow based latency calculations.</p>

<p><b>Parameters</b></p>
<p><i>pkt</i> Packet that has to be identified with its flow types.
<br/>
<i>user_param</i> The arbitrary user parameter passed in by the application when the callback was originally configured.</p>
<p><b>Returns</b></p>
<p>The flow_mask, representing the multiple flow types of a packet.</p>
<p>Definition at line <b>40</b> of file <b>rte_latencystats.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_latencystats_init (uint64_t samp_intvl, <b>rte_latency_stats_flow_type_fn</b> user_cb)</h3>
<p>Registers Rx/Tx callbacks for each active port, queue.</p>

<p><b>Parameters</b></p>
<p><i>samp_intvl</i> Sampling time period in nano seconds, at which packet should be marked with time stamp.
<br/>
<i>user_cb</i> Note: This param is for future flow based latency stats implementation. User callback to be called to get flow types of a packet. Used for flow based latency calculation. If the value is NULL, global stats will be calculated, else flow based latency stats will be calculated. For now just pass on the NULL value to this param.</p>
<p><b>Returns</b></p>
<p>-1 : On error -ENOMEM: On error 0 : On success</p> <h3>int32_t rte_latencystats_update (void )</h3>
<p>Calculates the latency and jitter values internally, exposing the updated values via <i>rte_latencystats_get</i> or the rte_metrics API.</p>
<p><b>Returns</b></p>
<p>: 0 : on Success &lt; 0 : Error in updating values.</p> <h3>int rte_latencystats_uninit (void )</h3>
<p>Removes registered Rx/Tx callbacks for each active port, queue.</p>

<p><b>Returns</b></p>
<p>-1: On error 0: On success</p> <h3>int rte_latencystats_get_names (struct <b>rte_metric_name</b> * names, uint16_t size)</h3>
<p>Retrieve names of latency statistics</p>

<p><b>Parameters</b></p>
<p><i>names</i> Block of memory to insert names into. Must be at least size in capacity. If set to NULL, function returns required capacity.
<br/>
<i>size</i> Capacity of latency stats names (number of names).</p>
<p><b>Returns</b></p> <ul> <li>positive value lower or equal to size: success. The return value is the number of entries filled in the stats table.</li> <li>positive value higher than size: error, the given statistics table is too small. The return value corresponds to the size that should be given to succeed. The entries in the table are not valid and shall not be used by the caller.</li>
</ul> <h3>int rte_latencystats_get (struct <b>rte_metric_value</b> * values, uint16_t size)</h3>
<p>Retrieve latency statistics.</p>

<p><b>Parameters</b></p>
<p><i>values</i> A pointer to a table of structure of type <i></i><b>rte_metric_value</b><i></i><b> to be filled with latency statistics ids and values. This parameter can be set to NULL if size is 0.</b>
<br/>
<i>size</i> The size of the stats table, which should be large enough to store all the latency stats.</p>
<p><b>Returns</b></p> <ul> <li>positive value lower or equal to size: success. The return value is the number of entries filled in the stats table.</li> <li>positive value higher than size: error, the given statistics table is too small. The return value corresponds to the size that should be given to succeed. The entries in the table are not valid and shall not be used by the caller. -ENOMEM: On failure.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
