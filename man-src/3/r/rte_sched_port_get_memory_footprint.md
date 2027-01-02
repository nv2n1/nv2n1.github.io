---
title: "rte_sched_port_get_memory_footprint(3)"
name: "rte_sched_port_get_memory_footprint"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_sched_port_get_memory_footprint/"
description: "rte_sched.h"
---

<p>rte_sched.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_mbuf.h&gt;
#include &lt;rte_meter.h&gt;
#include 'rte_red.h'
#include 'rte_pie.h'</code></pre><h3>Data Structures</h3><p>struct rte_sched_subport_stats struct rte_sched_queue_stats struct rte_sched_port_params</p><h3>Macros</h3><pre><code>#define RTE_SCHED_QUEUES_PER_PIPE 16
#define RTE_SCHED_BE_QUEUES_PER_PIPE 4
#define RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE (RTE_SCHED_QUEUES_PER_PIPE - RTE_SCHED_BE_QUEUES_PER_PIPE + 1)
#define RTE_SCHED_TRAFFIC_CLASS_BE (RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE - 1)</code></pre><h3>Enumerations</h3><p>enum rte_sched_cman_mode { RTE_SCHED_CMAN_RED, RTE_SCHED_CMAN_PIE }</p><h3>Functions</h3><pre><code>void rte_sched_port_free (struct rte_sched_port *port)
struct rte_sched_port * rte_sched_port_config (struct rte_sched_port_params *params) __rte_malloc __rte_dealloc(rte_sched_port_free
struct rte_sched_port int rte_sched_subport_pipe_profile_add (struct rte_sched_port *port, uint32_t subport_id, struct rte_sched_pipe_params *params, uint32_t *pipe_profile_id)
int rte_sched_port_subport_profile_add (struct rte_sched_port *port, struct rte_sched_subport_profile_params *profile, uint32_t *subport_profile_id)
int rte_sched_subport_config (struct rte_sched_port *port, uint32_t subport_id, struct rte_sched_subport_params *params, uint32_t subport_profile_id)
int rte_sched_pipe_config (struct rte_sched_port *port, uint32_t subport_id, uint32_t pipe_id, int32_t pipe_profile)
uint32_t rte_sched_port_get_memory_footprint (struct rte_sched_port_params *port_params, struct rte_sched_subport_params **subport_params)
int rte_sched_subport_read_stats (struct rte_sched_port *port, uint32_t subport_id, struct rte_sched_subport_stats *stats, uint32_t *tc_ov)
int rte_sched_queue_read_stats (struct rte_sched_port *port, uint32_t queue_id, struct rte_sched_queue_stats *stats, uint16_t *qlen)
void rte_sched_port_pkt_write (struct rte_sched_port *port, struct rte_mbuf *pkt, uint32_t subport, uint32_t pipe, uint32_t traffic_class, uint32_t queue, enum rte_color color)
void rte_sched_port_pkt_read_tree_path (struct rte_sched_port *port, const struct rte_mbuf *pkt, uint32_t *subport, uint32_t *pipe, uint32_t *traffic_class, uint32_t *queue)
int rte_sched_port_enqueue (struct rte_sched_port *port, struct rte_mbuf **pkts, uint32_t n_pkts)
int rte_sched_port_dequeue (struct rte_sched_port *port, struct rte_mbuf **pkts, uint32_t n_pkts)
int rte_sched_subport_tc_ov_config (struct rte_sched_port *port, uint32_t subport_id, bool tc_ov_enable)</code></pre><h2>Detailed Description</h2>
<p>RTE Hierarchical Scheduler</p>

<p>The hierarchical scheduler prioritizes the transmission of packets from different users and traffic classes according to the Service Level Agreements (SLAs) defined for the current network node.</p>

<p>The scheduler supports thousands of packet queues grouped under a 5-level hierarchy:</p>
<dl> 
<dt>1.</dt> 
<dd>Port:</dd> 
<dt> •</dt> 
<dd>Typical usage: output Ethernet port;</dd> 
<dt> •</dt> 
<dd>Multiple ports are scheduled in round robin order with equal priority;</dd> 
<dt>2.</dt> 
<dd>Subport:</dd> 
<dt> •</dt> 
<dd>Typical usage: group of users;</dd> 
<dt> •</dt> 
<dd>Traffic shaping using the token bucket algorithm (one bucket per subport);</dd> 
<dt> •</dt> 
<dd>Upper limit enforced per traffic class at subport level;</dd> 
<dt> •</dt> 
<dd>Lower priority traffic classes able to reuse subport bandwidth currently unused by higher priority traffic classes of the same subport;</dd> 
<dt> •</dt> 
<dd>When any subport traffic class is oversubscribed (configuration time event), the usage of subport member pipes with high demand for that traffic class pipes is truncated to a dynamically adjusted value with no impact to low demand pipes;</dd> 
<dt>3.</dt> 
<dd>Pipe:</dd> 
<dt> •</dt> 
<dd>Typical usage: individual user/subscriber;</dd> 
<dt> •</dt> 
<dd>Traffic shaping using the token bucket algorithm (one bucket per pipe);</dd> 
<dt>4.</dt> 
<dd>Traffic class:</dd> 
<dt> •</dt> 
<dd>Traffic classes of the same pipe handled in strict priority order;</dd> 
<dt> •</dt> 
<dd>Upper limit enforced per traffic class at the pipe level;</dd> 
<dt> •</dt> 
<dd>Lower priority traffic classes able to reuse pipe bandwidth currently unused by higher priority traffic classes of the same pipe;</dd> 
<dt>5.</dt> 
<dd>Queue:</dd> 
<dt> •</dt> 
<dd>Typical usage: queue hosting packets from one or multiple connections of same traffic class belonging to the same user;</dd> 
<dt> •</dt> 
<dd>Weighted Round Robin (WRR) is used to service the queues within same pipe lowest priority traffic class (best-effort).</dd>
</dl>
<p>Definition in file <b>rte_sched.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_SCHED_QUEUES_PER_PIPE 16</h3>
<p>Congestion Management Maximum number of queues per pipe. Note that the multiple queues (power of 2) can only be assigned to lowest priority (best-effort) traffic class. Other higher priority traffic classes can only have one queue. Can not change.</p>

<p><b>See also</b></p>
<p>struct <b>rte_sched_port_params</b></p>
<p>Definition at line <b>74</b> of file <b>rte_sched.h</b>.</p> <h3>#define RTE_SCHED_BE_QUEUES_PER_PIPE 4</h3>
<p>Number of WRR queues for best-effort traffic class per pipe.</p>

<p><b>See also</b></p>
<p>struct rte_sched_pipe_params</p>
<p>Definition at line <b>80</b> of file <b>rte_sched.h</b>.</p> <h3>#define RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE (<b>RTE_SCHED_QUEUES_PER_PIPE</b> - <b>RTE_SCHED_BE_QUEUES_PER_PIPE</b> + 1)</h3>
<p>Number of traffic classes per pipe (as well as subport).</p>
<p><b>See also</b></p>
<p>struct rte_sched_subport_params</p>
<p>struct rte_sched_pipe_params</p> <p>Definition at line <b>86</b> of file <b>rte_sched.h</b>.</p> <h3>#define RTE_SCHED_TRAFFIC_CLASS_BE (<b>RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE</b> - 1)</h3>
<p>Best-effort traffic class ID Can not change.</p>
<p>Definition at line <b>92</b> of file <b>rte_sched.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_sched_cman_mode</b></h3>
<p>Congestion Management (CMAN) mode</p>

<p>This is used for controlling the admission of packets into a packet queue or group of packet queues on congestion.</p>

<p>The <i>Random Early Detection (RED)</i> algorithm works by proactively dropping more and more input packets as the queue occupancy builds up. When the queue is full or almost full, RED effectively works as <i>tail drop</i>. The <i>Weighted RED</i> algorithm uses a separate set of RED thresholds for each packet color.</p>

<p>Similar to RED, Proportional Integral Controller Enhanced (PIE) randomly drops a packet at the onset of the congestion and tries to control the latency around the target value. The congestion detection, however, is based on the queueing latency instead of the queue length like RED. For more information, refer RFC8033.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_SCHED_CMAN_RED </i></b></dt> 
<dd>Random Early Detection (RED)</dd> 
<dt><b><i>RTE_SCHED_CMAN_PIE </i></b></dt> 
<dd>Proportional Integral Controller Enhanced (PIE)</dd>
</dl>
<p>Definition at line <b>127</b> of file <b>rte_sched.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_sched_port_free (struct rte_sched_port * port)</h3>
<p>Hierarchical scheduler port free</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to port scheduler instance. If port is NULL, no operation is performed.</p> <h3>struct rte_sched_port * rte_sched_port_config (struct <b>rte_sched_port_params</b> * params)</h3>
<p>Hierarchical scheduler port configuration</p>

<p><b>Parameters</b></p>
<p><i>params</i> Port scheduler configuration parameter structure</p>
<p><b>Returns</b></p>
<p>Handle to port scheduler instance upon success or NULL otherwise.</p> <h3>struct rte_sched_port int rte_sched_subport_pipe_profile_add (struct rte_sched_port * port, uint32_t subport_id, struct rte_sched_pipe_params * params, uint32_t * pipe_profile_id)</h3>
<p>Hierarchical scheduler pipe profile add</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to port scheduler instance
<br/>
<i>subport_id</i> Subport ID
<br/>
<i>params</i> Pipe profile parameters
<br/>
<i>pipe_profile_id</i> Set to valid profile id when profile is added successfully.</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>int rte_sched_port_subport_profile_add (struct rte_sched_port * port, struct rte_sched_subport_profile_params * profile, uint32_t * subport_profile_id)</h3>
<p>Hierarchical scheduler subport bandwidth profile add Note that this function is safe to use in runtime for adding new subport bandwidth profile as it doesn't have any impact on hierarchical structure of the scheduler.</p>
<p><b>Parameters</b></p>
<p><i>port</i> Handle to port scheduler instance
<br/>
<i>profile</i> Subport bandwidth profile
<br/>
<i>subport_profile_id</i> Subport profile id</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>int rte_sched_subport_config (struct rte_sched_port * port, uint32_t subport_id, struct rte_sched_subport_params * params, uint32_t subport_profile_id)</h3>
<p>Hierarchical scheduler subport configuration Note that this function is safe to use at runtime to configure subport bandwidth profile.</p>
<p><b>Parameters</b></p>
<p><i>port</i> Handle to port scheduler instance
<br/>
<i>subport_id</i> Subport ID
<br/>
<i>params</i> Subport configuration parameters. Must be non-NULL for first invocation (i.e initialization) for a given subport. Ignored (recommended value is NULL) for all subsequent invocation on the same subport.
<br/>
<i>subport_profile_id</i> ID of subport bandwidth profile</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>int rte_sched_pipe_config (struct rte_sched_port * port, uint32_t subport_id, uint32_t pipe_id, int32_t pipe_profile)</h3>
<p>Hierarchical scheduler pipe configuration</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to port scheduler instance
<br/>
<i>subport_id</i> Subport ID
<br/>
<i>pipe_id</i> Pipe ID within subport
<br/>
<i>pipe_profile</i> ID of subport-level pre-configured pipe profile</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>uint32_t rte_sched_port_get_memory_footprint (struct <b>rte_sched_port_params</b> * port_params, struct rte_sched_subport_params ** subport_params)</h3>
<p>Hierarchical scheduler memory footprint size per port</p>

<p><b>Parameters</b></p>
<p><i>port_params</i> Port scheduler configuration parameter structure
<br/>
<i>subport_params</i> Array of subport parameter structures</p>
<p><b>Returns</b></p>
<p>Memory footprint size in bytes upon success, 0 otherwise</p> <h3>int rte_sched_subport_read_stats (struct rte_sched_port * port, uint32_t subport_id, struct <b>rte_sched_subport_stats</b> * stats, uint32_t * tc_ov)</h3>
<p>Hierarchical scheduler subport statistics read</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to port scheduler instance
<br/>
<i>subport_id</i> Subport ID
<br/>
<i>stats</i> Pointer to pre-allocated subport statistics structure where the statistics counters should be stored
<br/>
<i>tc_ov</i> Pointer to pre-allocated RTE_SCHED_TRAFFIC_CLASSES_PER_PIPE-entry array where the oversubscription status for each of the subport traffic classes should be stored.</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>int rte_sched_queue_read_stats (struct rte_sched_port * port, uint32_t queue_id, struct <b>rte_sched_queue_stats</b> * stats, uint16_t * qlen)</h3>
<p>Hierarchical scheduler queue statistics read</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to port scheduler instance
<br/>
<i>queue_id</i> Queue ID within port scheduler
<br/>
<i>stats</i> Pointer to pre-allocated subport statistics structure where the statistics counters should be stored
<br/>
<i>qlen</i> Pointer to pre-allocated variable where the current queue length should be stored.</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>void rte_sched_port_pkt_write (struct rte_sched_port * port, struct <b>rte_mbuf</b> * pkt, uint32_t subport, uint32_t pipe, uint32_t traffic_class, uint32_t queue, enum <b>rte_color</b> color)</h3>
<p>Scheduler hierarchy path write to packet descriptor. Typically called by the packet classification stage.</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to port scheduler instance
<br/>
<i>pkt</i> Packet descriptor handle
<br/>
<i>subport</i> Subport ID
<br/>
<i>pipe</i> Pipe ID within subport
<br/>
<i>traffic_class</i> Traffic class ID within pipe (0 .. RTE_SCHED_TRAFFIC_CLASS_BE)
<br/>
<i>queue</i> Queue ID within pipe traffic class, 0 for high priority TCs, and 0 .. (RTE_SCHED_BE_QUEUES_PER_PIPE - 1) for best-effort TC
<br/>
<i>color</i> Packet color set</p> <h3>void rte_sched_port_pkt_read_tree_path (struct rte_sched_port * port, const struct <b>rte_mbuf</b> * pkt, uint32_t * subport, uint32_t * pipe, uint32_t * traffic_class, uint32_t * queue)</h3>
<p>Scheduler hierarchy path read from packet descriptor (struct <b>rte_mbuf</b>). Typically called as part of the hierarchical scheduler enqueue operation. The subport, pipe, traffic class and queue parameters need to be pre-allocated by the caller.</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to port scheduler instance
<br/>
<i>pkt</i> Packet descriptor handle
<br/>
<i>subport</i> Subport ID
<br/>
<i>pipe</i> Pipe ID within subport
<br/>
<i>traffic_class</i> Traffic class ID within pipe (0 .. RTE_SCHED_TRAFFIC_CLASS_BE)
<br/>
<i>queue</i> Queue ID within pipe traffic class, 0 for high priority TCs, and 0 .. (RTE_SCHED_BE_QUEUES_PER_PIPE - 1) for best-effort TC</p> <h3>int rte_sched_port_enqueue (struct rte_sched_port * port, struct <b>rte_mbuf</b> ** pkts, uint32_t n_pkts)</h3>
<p>Hierarchical scheduler port enqueue. Writes up to n_pkts to port scheduler and returns the number of packets actually written. For each packet, the port scheduler queue to write the packet to is identified by reading the hierarchy path from the packet descriptor; if the queue is full or congested and the packet is not written to the queue, then the packet is automatically dropped without any action required from the caller.</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to port scheduler instance
<br/>
<i>pkts</i> Array storing the packet descriptor handles
<br/>
<i>n_pkts</i> Number of packets to enqueue from the pkts array into the port scheduler</p>
<p><b>Returns</b></p>
<p>Number of packets successfully enqueued</p> <h3>int rte_sched_port_dequeue (struct rte_sched_port * port, struct <b>rte_mbuf</b> ** pkts, uint32_t n_pkts)</h3>
<p>Hierarchical scheduler port dequeue. Reads up to n_pkts from the port scheduler and stores them in the pkts array and returns the number of packets actually read. The pkts array needs to be pre-allocated by the caller with at least n_pkts entries.</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to port scheduler instance
<br/>
<i>pkts</i> Pre-allocated packet descriptor array where the packets dequeued from the port scheduler should be stored
<br/>
<i>n_pkts</i> Number of packets to dequeue from the port scheduler</p>
<p><b>Returns</b></p>
<p>Number of packets successfully dequeued and placed in the pkts array</p> <h3>int rte_sched_subport_tc_ov_config (struct rte_sched_port * port, uint32_t subport_id, bool tc_ov_enable)</h3>
<p>Hierarchical scheduler subport traffic class oversubscription enable/disable. This function should be called at the time of subport initialization.</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to port scheduler instance
<br/>
<i>subport_id</i> Subport ID
<br/>
<i>tc_ov_enable</i> Boolean flag to enable/disable TC OV</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
