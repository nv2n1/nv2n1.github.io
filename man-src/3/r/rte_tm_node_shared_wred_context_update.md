---
title: "rte_tm_node_shared_wred_context_update(3)"
name: "rte_tm_node_shared_wred_context_update"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tm_node_shared_wred_context_update/"
description: "rte_tm.h"
---

<p>rte_tm.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_meter.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_tm_node_stats struct rte_tm_capabilities struct rte_tm_level_capabilities struct rte_tm_node_capabilities struct rte_tm_red_params struct rte_tm_wred_params struct rte_tm_token_bucket struct rte_tm_shaper_params struct rte_tm_node_params struct rte_tm_error</p><h3>Macros</h3><pre><code>#define RTE_TM_ETH_FRAMING_OVERHEAD 20
#define RTE_TM_ETH_FRAMING_OVERHEAD_FCS 24
#define RTE_TM_WRED_PROFILE_ID_NONE UINT32_MAX
#define RTE_TM_SHAPER_PROFILE_ID_NONE UINT32_MAX
#define RTE_TM_NODE_ID_NULL UINT32_MAX
#define RTE_TM_NODE_LEVEL_ID_ANY UINT32_MAX</code></pre><h3>Enumerations</h3><p>enum rte_tm_stats_type { RTE_TM_STATS_N_PKTS = 1 &lt;&lt; 0, RTE_TM_STATS_N_BYTES = 1 &lt;&lt; 1, RTE_TM_STATS_N_PKTS_GREEN_DROPPED = 1 &lt;&lt; 2, RTE_TM_STATS_N_PKTS_YELLOW_DROPPED = 1 &lt;&lt; 3, RTE_TM_STATS_N_PKTS_RED_DROPPED = 1 &lt;&lt; 4, RTE_TM_STATS_N_BYTES_GREEN_DROPPED = 1 &lt;&lt; 5, RTE_TM_STATS_N_BYTES_YELLOW_DROPPED = 1 &lt;&lt; 6, RTE_TM_STATS_N_BYTES_RED_DROPPED = 1 &lt;&lt; 7, RTE_TM_STATS_N_PKTS_QUEUED = 1 &lt;&lt; 8, RTE_TM_STATS_N_BYTES_QUEUED = 1 &lt;&lt; 9 } enum rte_tm_dynamic_update_type { RTE_TM_UPDATE_NODE_PARENT_KEEP_LEVEL = 1 &lt;&lt; 0, RTE_TM_UPDATE_NODE_PARENT_CHANGE_LEVEL = 1 &lt;&lt; 1, RTE_TM_UPDATE_NODE_ADD_DELETE = 1 &lt;&lt; 2, RTE_TM_UPDATE_NODE_SUSPEND_RESUME = 1 &lt;&lt; 3, RTE_TM_UPDATE_NODE_WFQ_WEIGHT_MODE = 1 &lt;&lt; 4, RTE_TM_UPDATE_NODE_N_SP_PRIORITIES = 1 &lt;&lt; 5, RTE_TM_UPDATE_NODE_CMAN = 1 &lt;&lt; 6, RTE_TM_UPDATE_NODE_STATS = 1 &lt;&lt; 7 } enum rte_tm_cman_mode { RTE_TM_CMAN_TAIL_DROP = 0, RTE_TM_CMAN_HEAD_DROP, RTE_TM_CMAN_WRED } enum rte_tm_error_type { RTE_TM_ERROR_TYPE_NONE, RTE_TM_ERROR_TYPE_UNSPECIFIED, RTE_TM_ERROR_TYPE_CAPABILITIES, RTE_TM_ERROR_TYPE_LEVEL_ID, RTE_TM_ERROR_TYPE_WRED_PROFILE, RTE_TM_ERROR_TYPE_WRED_PROFILE_GREEN, RTE_TM_ERROR_TYPE_WRED_PROFILE_YELLOW, RTE_TM_ERROR_TYPE_WRED_PROFILE_RED, RTE_TM_ERROR_TYPE_WRED_PROFILE_ID, RTE_TM_ERROR_TYPE_SHARED_WRED_CONTEXT_ID, RTE_TM_ERROR_TYPE_SHAPER_PROFILE, RTE_TM_ERROR_TYPE_SHAPER_PROFILE_COMMITTED_RATE, RTE_TM_ERROR_TYPE_SHAPER_PROFILE_COMMITTED_SIZE, RTE_TM_ERROR_TYPE_SHAPER_PROFILE_PEAK_RATE, RTE_TM_ERROR_TYPE_SHAPER_PROFILE_PEAK_SIZE, RTE_TM_ERROR_TYPE_SHAPER_PROFILE_PKT_ADJUST_LEN, RTE_TM_ERROR_TYPE_SHAPER_PROFILE_PACKET_MODE, RTE_TM_ERROR_TYPE_SHAPER_PROFILE_ID, RTE_TM_ERROR_TYPE_SHARED_SHAPER_ID, RTE_TM_ERROR_TYPE_NODE_PARENT_NODE_ID, RTE_TM_ERROR_TYPE_NODE_PRIORITY, RTE_TM_ERROR_TYPE_NODE_WEIGHT, RTE_TM_ERROR_TYPE_NODE_PARAMS, RTE_TM_ERROR_TYPE_NODE_PARAMS_SHAPER_PROFILE_ID, RTE_TM_ERROR_TYPE_NODE_PARAMS_SHARED_SHAPER_ID, RTE_TM_ERROR_TYPE_NODE_PARAMS_N_SHARED_SHAPERS, RTE_TM_ERROR_TYPE_NODE_PARAMS_WFQ_WEIGHT_MODE, RTE_TM_ERROR_TYPE_NODE_PARAMS_N_SP_PRIORITIES, RTE_TM_ERROR_TYPE_NODE_PARAMS_CMAN, RTE_TM_ERROR_TYPE_NODE_PARAMS_WRED_PROFILE_ID, RTE_TM_ERROR_TYPE_NODE_PARAMS_SHARED_WRED_CONTEXT_ID, RTE_TM_ERROR_TYPE_NODE_PARAMS_N_SHARED_WRED_CONTEXTS, RTE_TM_ERROR_TYPE_NODE_PARAMS_STATS, RTE_TM_ERROR_TYPE_NODE_ID }</p><h3>Functions</h3><pre><code>int rte_tm_get_number_of_leaf_nodes (uint16_t port_id, uint32_t *n_leaf_nodes, struct rte_tm_error *error)
int rte_tm_node_type_get (uint16_t port_id, uint32_t node_id, int *is_leaf, struct rte_tm_error *error)
int rte_tm_capabilities_get (uint16_t port_id, struct rte_tm_capabilities *cap, struct rte_tm_error *error)
int rte_tm_level_capabilities_get (uint16_t port_id, uint32_t level_id, struct rte_tm_level_capabilities *cap, struct rte_tm_error *error)
int rte_tm_node_capabilities_get (uint16_t port_id, uint32_t node_id, struct rte_tm_node_capabilities *cap, struct rte_tm_error *error)
int rte_tm_wred_profile_add (uint16_t port_id, uint32_t wred_profile_id, const struct rte_tm_wred_params *profile, struct rte_tm_error *error)
int rte_tm_wred_profile_delete (uint16_t port_id, uint32_t wred_profile_id, struct rte_tm_error *error)
int rte_tm_shared_wred_context_add_update (uint16_t port_id, uint32_t shared_wred_context_id, uint32_t wred_profile_id, struct rte_tm_error *error)
int rte_tm_shared_wred_context_delete (uint16_t port_id, uint32_t shared_wred_context_id, struct rte_tm_error *error)
int rte_tm_shaper_profile_add (uint16_t port_id, uint32_t shaper_profile_id, const struct rte_tm_shaper_params *profile, struct rte_tm_error *error)
int rte_tm_shaper_profile_delete (uint16_t port_id, uint32_t shaper_profile_id, struct rte_tm_error *error)
int rte_tm_shared_shaper_add_update (uint16_t port_id, uint32_t shared_shaper_id, uint32_t shaper_profile_id, struct rte_tm_error *error)
int rte_tm_shared_shaper_delete (uint16_t port_id, uint32_t shared_shaper_id, struct rte_tm_error *error)
int rte_tm_node_add (uint16_t port_id, uint32_t node_id, uint32_t parent_node_id, uint32_t priority, uint32_t weight, uint32_t level_id, const struct rte_tm_node_params *params, struct rte_tm_error *error)
__rte_experimental int rte_tm_node_query (uint16_t port_id, uint32_t node_id, uint32_t *parent_node_id, uint32_t *priority, uint32_t *weight, uint32_t *level_id, struct rte_tm_node_params *params, struct rte_tm_error *error)
int rte_tm_node_delete (uint16_t port_id, uint32_t node_id, struct rte_tm_error *error)
int rte_tm_node_suspend (uint16_t port_id, uint32_t node_id, struct rte_tm_error *error)
int rte_tm_node_resume (uint16_t port_id, uint32_t node_id, struct rte_tm_error *error)
int rte_tm_hierarchy_commit (uint16_t port_id, int clear_on_fail, struct rte_tm_error *error)
int rte_tm_node_parent_update (uint16_t port_id, uint32_t node_id, uint32_t parent_node_id, uint32_t priority, uint32_t weight, struct rte_tm_error *error)
int rte_tm_node_shaper_update (uint16_t port_id, uint32_t node_id, uint32_t shaper_profile_id, struct rte_tm_error *error)
int rte_tm_node_shared_shaper_update (uint16_t port_id, uint32_t node_id, uint32_t shared_shaper_id, int add, struct rte_tm_error *error)
int rte_tm_node_stats_update (uint16_t port_id, uint32_t node_id, uint64_t stats_mask, struct rte_tm_error *error)
int rte_tm_node_wfq_weight_mode_update (uint16_t port_id, uint32_t node_id, int *wfq_weight_mode, uint32_t n_sp_priorities, struct rte_tm_error *error)
int rte_tm_node_cman_update (uint16_t port_id, uint32_t node_id, enum rte_tm_cman_mode cman, struct rte_tm_error *error)
int rte_tm_node_wred_context_update (uint16_t port_id, uint32_t node_id, uint32_t wred_profile_id, struct rte_tm_error *error)
int rte_tm_node_shared_wred_context_update (uint16_t port_id, uint32_t node_id, uint32_t shared_wred_context_id, int add, struct rte_tm_error *error)
int rte_tm_node_stats_read (uint16_t port_id, uint32_t node_id, struct rte_tm_node_stats *stats, uint64_t *stats_mask, int clear, struct rte_tm_error *error)
int rte_tm_mark_vlan_dei (uint16_t port_id, int mark_green, int mark_yellow, int mark_red, struct rte_tm_error *error)
int rte_tm_mark_ip_ecn (uint16_t port_id, int mark_green, int mark_yellow, int mark_red, struct rte_tm_error *error)
int rte_tm_mark_ip_dscp (uint16_t port_id, int mark_green, int mark_yellow, int mark_red, struct rte_tm_error *error)</code></pre><h2>Detailed Description</h2>
<p>RTE Generic Traffic Manager API</p>

<p>This interface provides the ability to configure the traffic manager in a generic way. It includes features such as: hierarchical scheduling, traffic shaping, congestion management, packet marking, etc.</p>
<p>Definition in file <b>rte_tm.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_TM_ETH_FRAMING_OVERHEAD 20</h3>
<p>Ethernet framing overhead.</p>

<p>Overhead fields per Ethernet frame:</p>
<dl> 
<dt>1.</dt> 
<dd>Preamble: 7 bytes;</dd> 
<dt>2.</dt> 
<dd>Start of Frame Delimiter (SFD): 1 byte;</dd> 
<dt>3.</dt> 
<dd>Inter-Frame Gap (IFG): 12 bytes.</dd>
</dl>
<p>One of the typical values for the <i>pkt_length_adjust</i> field of the shaper profile.</p>

<p><b>See also</b></p>
<p>struct <b>rte_tm_shaper_params</b></p>
<p>Definition at line <b>42</b> of file <b>rte_tm.h</b>.</p> <h3>#define RTE_TM_ETH_FRAMING_OVERHEAD_FCS 24</h3>
<p>Ethernet framing overhead including the Frame Check Sequence (FCS) field. Useful when FCS is generated and added at the end of the Ethernet frame on Tx side without any SW intervention.</p>

<p>One of the typical values for the pkt_length_adjust field of the shaper profile.</p>

<p><b>See also</b></p>
<p>struct <b>rte_tm_shaper_params</b></p>
<p>Definition at line <b>54</b> of file <b>rte_tm.h</b>.</p> <h3>#define RTE_TM_WRED_PROFILE_ID_NONE UINT32_MAX</h3>
<p>Invalid WRED profile ID.</p>

<p><b>See also</b></p>
<p>struct <b>rte_tm_node_params</b></p>
<p><b>rte_tm_node_add()</b></p>

<p><b>rte_tm_node_wred_context_update()</b></p> <p>Definition at line <b>63</b> of file <b>rte_tm.h</b>.</p> <h3>#define RTE_TM_SHAPER_PROFILE_ID_NONE UINT32_MAX</h3>
<p>Invalid shaper profile ID.</p>

<p><b>See also</b></p>
<p>struct <b>rte_tm_node_params</b></p>
<p><b>rte_tm_node_add()</b></p>

<p><b>rte_tm_node_shaper_update()</b></p> <p>Definition at line <b>72</b> of file <b>rte_tm.h</b>.</p> <h3>#define RTE_TM_NODE_ID_NULL UINT32_MAX</h3>
<p>Node ID for the parent of the root node.</p>

<p><b>See also</b></p>
<p><b>rte_tm_node_add()</b></p>
<p>Definition at line <b>79</b> of file <b>rte_tm.h</b>.</p> <h3>#define RTE_TM_NODE_LEVEL_ID_ANY UINT32_MAX</h3>
<p>Node level ID used to disable level ID checking.</p>

<p><b>See also</b></p>
<p><b>rte_tm_node_add()</b></p>
<p>Definition at line <b>86</b> of file <b>rte_tm.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_tm_stats_type</b></h3>
<p>Node statistics counter type</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_TM_STATS_N_PKTS </i></b></dt> 
<dd>Number of packets scheduled from current node.</dd> 
<dt><b><i>RTE_TM_STATS_N_BYTES </i></b></dt> 
<dd>Number of bytes scheduled from current node.</dd> 
<dt><b><i>RTE_TM_STATS_N_PKTS_GREEN_DROPPED </i></b></dt> 
<dd>Number of green packets dropped by current leaf node.</dd> 
<dt><b><i>RTE_TM_STATS_N_PKTS_YELLOW_DROPPED </i></b></dt> 
<dd>Number of yellow packets dropped by current leaf node.</dd> 
<dt><b><i>RTE_TM_STATS_N_PKTS_RED_DROPPED </i></b></dt> 
<dd>Number of red packets dropped by current leaf node.</dd> 
<dt><b><i>RTE_TM_STATS_N_BYTES_GREEN_DROPPED </i></b></dt> 
<dd>Number of green bytes dropped by current leaf node.</dd> 
<dt><b><i>RTE_TM_STATS_N_BYTES_YELLOW_DROPPED </i></b></dt> 
<dd>Number of yellow bytes dropped by current leaf node.</dd> 
<dt><b><i>RTE_TM_STATS_N_BYTES_RED_DROPPED </i></b></dt> 
<dd>Number of red bytes dropped by current leaf node.</dd> 
<dt><b><i>RTE_TM_STATS_N_PKTS_QUEUED </i></b></dt> 
<dd>Number of packets currently waiting in the packet queue of current leaf node.</dd> 
<dt><b><i>RTE_TM_STATS_N_BYTES_QUEUED </i></b></dt> 
<dd>Number of bytes currently waiting in the packet queue of current leaf node.</dd>
</dl>
<p>Definition at line <b>91</b> of file <b>rte_tm.h</b>.</p> <h3>enum <b>rte_tm_dynamic_update_type</b></h3>
<p>Traffic manager dynamic updates</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_TM_UPDATE_NODE_PARENT_KEEP_LEVEL </i></b></dt> 
<dd>Dynamic parent node update. The new parent node is located on same hierarchy level as the former parent node. Consequently, the node whose parent is changed preserves its hierarchy level.</dd> 
<dt><b><i>RTE_TM_UPDATE_NODE_PARENT_CHANGE_LEVEL </i></b></dt> 
<dd>Dynamic parent node update. The new parent node is located on different hierarchy level than the former parent node. Consequently, the node whose parent is changed also changes its hierarchy level.</dd> 
<dt><b><i>RTE_TM_UPDATE_NODE_ADD_DELETE </i></b></dt> 
<dd>Dynamic node add/delete.</dd> 
<dt><b><i>RTE_TM_UPDATE_NODE_SUSPEND_RESUME </i></b></dt> 
<dd>Suspend/resume nodes.</dd> 
<dt><b><i>RTE_TM_UPDATE_NODE_WFQ_WEIGHT_MODE </i></b></dt> 
<dd>Dynamic switch between byte-based and packet-based WFQ weights.</dd> 
<dt><b><i>RTE_TM_UPDATE_NODE_N_SP_PRIORITIES </i></b></dt> 
<dd>Dynamic update on number of SP priorities.</dd> 
<dt><b><i>RTE_TM_UPDATE_NODE_CMAN </i></b></dt> 
<dd>Dynamic update of congestion management mode for leaf nodes.</dd> 
<dt><b><i>RTE_TM_UPDATE_NODE_STATS </i></b></dt> 
<dd>Dynamic update of the set of enabled stats counter types.</dd>
</dl>
<p>Definition at line <b>164</b> of file <b>rte_tm.h</b>.</p> <h3>enum <b>rte_tm_cman_mode</b></h3>
<p>Congestion management (CMAN) mode</p>

<p>This is used for controlling the admission of packets into a packet queue or group of packet queues on congestion. On request of writing a new packet into the current queue while the queue is full, the <i>tail drop</i> algorithm drops the new packet while leaving the queue unmodified, as opposed to <i>head drop</i> algorithm, which drops the packet at the head of the queue (the oldest packet waiting in the queue) and admits the new packet at the tail of the queue.</p>

<p>The <i>Random Early Detection (RED)</i> algorithm works by proactively dropping more and more input packets as the queue occupancy builds up. When the queue is full or almost full, RED effectively works as <i>tail drop</i>. The <i>Weighted RED</i> algorithm uses a separate set of RED thresholds for each packet color.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_TM_CMAN_TAIL_DROP </i></b></dt> 
<dd>Tail drop</dd> 
<dt><b><i>RTE_TM_CMAN_HEAD_DROP </i></b></dt> 
<dd>Head drop</dd> 
<dt><b><i>RTE_TM_CMAN_WRED </i></b></dt> 
<dd>Weighted Random Early Detection (WRED)</dd>
</dl>
<p>Definition at line <b>955</b> of file <b>rte_tm.h</b>.</p> <h3>enum <b>rte_tm_error_type</b></h3>
<p>Verbose error types.</p>

<p>Most of them provide the type of the object referenced by struct <b>rte_tm_error::cause</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_TM_ERROR_TYPE_NONE </i></b></dt> 
<dd>No error.</dd> 
<dt><b><i>RTE_TM_ERROR_TYPE_UNSPECIFIED </i></b></dt> 
<dd>Cause unspecified.</dd>
</dl>
<p>Definition at line <b>1170</b> of file <b>rte_tm.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_tm_get_number_of_leaf_nodes (uint16_t port_id, uint32_t * n_leaf_nodes, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager get number of leaf nodes</p>

<p>Each leaf node sits on top of a Tx queue of the current Ethernet port. Therefore, the set of leaf nodes is predefined, their number is always equal to N (where N is the number of Tx queues configured for the current port) and their IDs are 0 .. (N-1).</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>n_leaf_nodes</i> Number of leaf nodes for the current port.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>int rte_tm_node_type_get (uint16_t port_id, uint32_t node_id, int * is_leaf, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node ID validate and type (i.e. leaf or non-leaf) get</p>

<p>The leaf nodes have predefined IDs in the range of 0 .. (N-1), where N is the number of Tx queues of the current Ethernet port. The non-leaf nodes have their IDs generated by the application outside of the above range, which is reserved for leaf nodes.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID value. Needs to be valid.
<br/>
<i>is_leaf</i> Set to non-zero value when node is leaf and to zero otherwise (non-leaf).
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>int rte_tm_capabilities_get (uint16_t port_id, struct <b>rte_tm_capabilities</b> * cap, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager capabilities get</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>cap</i> Traffic manager capabilities. Needs to be pre-allocated and valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>int rte_tm_level_capabilities_get (uint16_t port_id, uint32_t level_id, struct <b>rte_tm_level_capabilities</b> * cap, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager level capabilities get</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>level_id</i> The hierarchy level identifier. The value of 0 identifies the level of the root node.
<br/>
<i>cap</i> Traffic manager level capabilities. Needs to be pre-allocated and valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>int rte_tm_node_capabilities_get (uint16_t port_id, uint32_t node_id, struct <b>rte_tm_node_capabilities</b> * cap, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node capabilities get</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid.
<br/>
<i>cap</i> Traffic manager node capabilities. Needs to be pre-allocated and valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>int rte_tm_wred_profile_add (uint16_t port_id, uint32_t wred_profile_id, const struct <b>rte_tm_wred_params</b> * profile, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager WRED profile add</p>

<p>Create a new WRED profile with ID set to <i>wred_profile_id</i>. The new profile is used to create one or several WRED contexts.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>wred_profile_id</i> WRED profile ID for the new profile. Needs to be unused.
<br/>
<i>profile</i> WRED profile parameters. Needs to be pre-allocated and valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::cman_wred_context_n_max</b></p> <h3>int rte_tm_wred_profile_delete (uint16_t port_id, uint32_t wred_profile_id, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager WRED profile delete</p>

<p>Delete an existing WRED profile. This operation fails when there is currently at least one user (i.e. WRED context) of this WRED profile.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>wred_profile_id</i> WRED profile ID. Needs to be the valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::cman_wred_context_n_max</b></p> <h3>int rte_tm_shared_wred_context_add_update (uint16_t port_id, uint32_t shared_wred_context_id, uint32_t wred_profile_id, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager shared WRED context add or update</p>

<p>When <i>shared_wred_context_id</i> is invalid, a new WRED context with this ID is created by using the WRED profile identified by <i>wred_profile_id</i>.</p>

<p>When <i>shared_wred_context_id</i> is valid, this WRED context is no longer using the profile previously assigned to it and is updated to use the profile identified by <i>wred_profile_id</i>.</p>

<p>A valid shared WRED context can be assigned to several hierarchy leaf nodes configured to use WRED as the congestion management mode.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>shared_wred_context_id</i> Shared WRED context ID
<br/>
<i>wred_profile_id</i> WRED profile ID. Needs to be the valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::cman_wred_context_shared_n_max</b></p> <h3>int rte_tm_shared_wred_context_delete (uint16_t port_id, uint32_t shared_wred_context_id, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager shared WRED context delete</p>

<p>Delete an existing shared WRED context. This operation fails when there is currently at least one user (i.e. hierarchy leaf node) of this shared WRED context.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>shared_wred_context_id</i> Shared WRED context ID. Needs to be the valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::cman_wred_context_shared_n_max</b></p> <h3>int rte_tm_shaper_profile_add (uint16_t port_id, uint32_t shaper_profile_id, const struct <b>rte_tm_shaper_params</b> * profile, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager shaper profile add</p>

<p>Create a new shaper profile with ID set to <i>shaper_profile_id</i>. The new shaper profile is used to create one or several shapers.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>shaper_profile_id</i> Shaper profile ID for the new profile. Needs to be unused.
<br/>
<i>profile</i> Shaper profile parameters. Needs to be pre-allocated and valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::shaper_n_max</b></p> <h3>int rte_tm_shaper_profile_delete (uint16_t port_id, uint32_t shaper_profile_id, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager shaper profile delete</p>

<p>Delete an existing shaper profile. This operation fails when there is currently at least one user (i.e. shaper) of this shaper profile.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>shaper_profile_id</i> Shaper profile ID. Needs to be the valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::shaper_n_max</b></p> <h3>int rte_tm_shared_shaper_add_update (uint16_t port_id, uint32_t shared_shaper_id, uint32_t shaper_profile_id, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager shared shaper add or update</p>

<p>When <i>shared_shaper_id</i> is not a valid shared shaper ID, a new shared shaper with this ID is created using the shaper profile identified by <i>shaper_profile_id</i>.</p>

<p>When <i>shared_shaper_id</i> is a valid shared shaper ID, this shared shaper is no longer using the shaper profile previously assigned to it and is updated to use the shaper profile identified by <i>shaper_profile_id</i>.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>shared_shaper_id</i> Shared shaper ID
<br/>
<i>shaper_profile_id</i> Shaper profile ID. Needs to be the valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::shaper_shared_n_max</b></p> <h3>int rte_tm_shared_shaper_delete (uint16_t port_id, uint32_t shared_shaper_id, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager shared shaper delete</p>

<p>Delete an existing shared shaper. This operation fails when there is currently at least one user (i.e. hierarchy node) of this shared shaper.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>shared_shaper_id</i> Shared shaper ID. Needs to be the valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::shaper_shared_n_max</b></p> <h3>int rte_tm_node_add (uint16_t port_id, uint32_t node_id, uint32_t parent_node_id, uint32_t priority, uint32_t weight, uint32_t level_id, const struct <b>rte_tm_node_params</b> * params, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node add</p>

<p>Create new node and connect it as child of an existing node. The new node is further identified by <i>node_id</i>, which needs to be unused by any of the existing nodes. The parent node is identified by <i>parent_node_id</i>, which needs to be the valid ID of an existing non-leaf node. The parent node is going to use the provided SP <i>priority</i> and WFQ <i>weight</i> to schedule its new child node.</p>

<p>This function has to be called for both leaf and non-leaf nodes. In the case of leaf nodes (i.e. <i>node_id</i> is within the range of 0 .. (N-1), with N as the number of configured Tx queues of the current port), the leaf node is configured rather than created (as the set of leaf nodes is predefined) and it is also connected as child of an existing node.</p>

<p>The first node that is added becomes the root node and all the nodes that are subsequently added have to be added as descendants of the root node. The parent of the root node has to be specified as RTE_TM_NODE_ID_NULL and there can only be one node with this parent ID (i.e. the root node). Further restrictions for root node: needs to be non-leaf, its private shaper profile needs to be valid and single rate, cannot use any shared shapers.</p>

<p>When called before <b>rte_tm_hierarchy_commit()</b> invocation, this function is typically used to define the initial start-up hierarchy for the port. Provided that dynamic hierarchy updates are supported by the current port (as advertised in the port capability set), this function can be also called after the <b>rte_tm_hierarchy_commit()</b> invocation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be unused by any of the existing nodes.
<br/>
<i>parent_node_id</i> Parent node ID. Needs to be the valid.
<br/>
<i>priority</i> Node priority. The highest node priority is zero. Used by the SP algorithm running on the parent of the current node for scheduling this child node.
<br/>
<i>weight</i> Node weight. The node weight is relative to the weight sum of all siblings that have the same priority. The lowest weight is one. Used by the WFQ algorithm running on the parent of the current node for scheduling this child node.
<br/>
<i>level_id</i> Level ID that should be met by this node. The hierarchy level of the current node is already fully specified through its parent node (i.e. the level of this node is equal to the level of its parent node plus one), therefore the reason for providing this parameter is to enable the application to perform step-by-step checking of the node level during successive invocations of this function. When not desired, this check can be disabled by assigning value RTE_TM_NODE_LEVEL_ID_ANY to this parameter.
<br/>
<i>params</i> Node parameters. Needs to be pre-allocated and valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p><b>rte_tm_hierarchy_commit()</b></p>
<p><b>RTE_TM_UPDATE_NODE_ADD_DELETE</b></p>

<p><b>RTE_TM_NODE_LEVEL_ID_ANY</b></p>

<p>struct <b>rte_tm_capabilities</b></p> <h3>__rte_experimental int rte_tm_node_query (uint16_t port_id, uint32_t node_id, uint32_t * parent_node_id, uint32_t * priority, uint32_t * weight, uint32_t * level_id, struct <b>rte_tm_node_params</b> * params, struct <b>rte_tm_error</b> * error)</h3>
<p>Return information about a traffic management node</p>

<p>Return information about a hierarchy node, using the same format of parameters as was passed to the rte_rm_node_add() function. Each of the &quot;out&quot; parameters pointers (except error) may be passed as NULL if the information is not needed by the caller. For example, to one may check if a node id is in use by:</p>

<p>struct <b>rte_tm_error</b> error; int ret = rte_tm_node_query(port, node_id, NULL, NULL, NULL, NULL, NULL, &amp;error); if (ret == ENOENT) ...</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Should be a valid node id.
<br/>
<i>parent_node_id</i> Parent node ID.
<br/>
<i>priority</i> Node priority. The highest node priority is zero. Used by the SP algorithm running on the parent of the current node for scheduling this child node.
<br/>
<i>weight</i> Node weight. The node weight is relative to the weight sum of all siblings that have the same priority. The lowest weight is one. Used by the WFQ algorithm running on the parent of the current node for scheduling this child node.
<br/>
<i>level_id</i> The node level in the scheduler hierarchy.
<br/>
<i>params</i> Node parameters, as would be used when creating the node.
<br/>
<i>error</i> Error details. Filled in only on error. Must not be NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise. -EINVAL - port or node id value is invalid -ENOENT - no node exists with the provided id on the provided port</p> <h3>int rte_tm_node_delete (uint16_t port_id, uint32_t node_id, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node delete</p>

<p>Delete an existing node. This operation fails when this node currently has at least one user (i.e. child node).</p>

<p>When called before <b>rte_tm_hierarchy_commit()</b> invocation, this function is typically used to define the initial start-up hierarchy for the port. Provided that dynamic hierarchy updates are supported by the current port (as advertised in the port capability set), this function can be also called after the <b>rte_tm_hierarchy_commit()</b> invocation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p><b>RTE_TM_UPDATE_NODE_ADD_DELETE</b></p> <h3>int rte_tm_node_suspend (uint16_t port_id, uint32_t node_id, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node suspend</p>

<p>Suspend an existing node. While the node is in suspended state, no packet is scheduled from this node and its descendants. The node exits the suspended state through the node resume operation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p><b>rte_tm_node_resume()</b></p>
<p><b>RTE_TM_UPDATE_NODE_SUSPEND_RESUME</b></p> <h3>int rte_tm_node_resume (uint16_t port_id, uint32_t node_id, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node resume</p>

<p>Resume an existing node that is currently in suspended state. The node entered the suspended state as result of a previous node suspend operation.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p><b>rte_tm_node_suspend()</b></p>
<p><b>RTE_TM_UPDATE_NODE_SUSPEND_RESUME</b></p> <h3>int rte_tm_hierarchy_commit (uint16_t port_id, int clear_on_fail, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager hierarchy commit</p>

<p>This function is called during the port initialization phase (before the Ethernet port is started) to freeze the start-up hierarchy.</p>

<p>This function typically performs the following steps: a) It validates the start-up hierarchy that was previously defined for the current port through successive <b>rte_tm_node_add()</b> invocations; b) Assuming successful validation, it performs all the necessary port specific configuration operations to install the specified hierarchy on the current port, with immediate effect once the port is started.</p>

<p>This function fails when the currently configured hierarchy is not supported by the Ethernet port, in which case the user can abort or try out another hierarchy configuration (e.g. a hierarchy with less leaf nodes), which can be build from scratch (when <i>clear_on_fail</i> is enabled) or by modifying the existing hierarchy configuration (when <i>clear_on_fail</i> is disabled).</p>

<p>Note that this function can still fail due to other causes (e.g. not enough memory available in the system, etc), even though the specified hierarchy is supported in principle by the current port.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>clear_on_fail</i> On function call failure, hierarchy is cleared when this parameter is non-zero and preserved when this parameter is equal to zero.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p><b>rte_tm_node_add()</b></p>
<p><b>rte_tm_node_delete()</b></p> <h3>int rte_tm_node_parent_update (uint16_t port_id, uint32_t node_id, uint32_t parent_node_id, uint32_t priority, uint32_t weight, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node parent update</p>

<p>This function may be used to move a node and its children to a different parent. Additionally, if the new parent is the same as the current parent, this function will update the priority/weight of an existing node.</p>

<p>Restriction for root node: its parent cannot be changed.</p>

<p>This function can only be called after the <b>rte_tm_hierarchy_commit()</b> invocation. Its success depends on the port support for this operation, as advertised through the port capability set.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid.
<br/>
<i>parent_node_id</i> Node ID for the new parent. Needs to be valid.
<br/>
<i>priority</i> Node priority. The highest node priority is zero. Used by the SP algorithm running on the parent of the current node for scheduling this child node.
<br/>
<i>weight</i> Node weight. The node weight is relative to the weight sum of all siblings that have the same priority. The lowest weight is zero. Used by the WFQ algorithm running on the parent of the current node for scheduling this child node.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p><b>RTE_TM_UPDATE_NODE_PARENT_KEEP_LEVEL</b></p>
<p><b>RTE_TM_UPDATE_NODE_PARENT_CHANGE_LEVEL</b></p> <h3>int rte_tm_node_shaper_update (uint16_t port_id, uint32_t node_id, uint32_t shaper_profile_id, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node private shaper update</p>

<p>Restriction for the root node: its private shaper profile needs to be valid and single rate.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid.
<br/>
<i>shaper_profile_id</i> Shaper profile ID for the private shaper of the current node. Needs to be either valid shaper profile ID or RTE_TM_SHAPER_PROFILE_ID_NONE, with the latter disabling the private shaper of the current node.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::shaper_private_n_max</b></p> <h3>int rte_tm_node_shared_shaper_update (uint16_t port_id, uint32_t node_id, uint32_t shared_shaper_id, int add, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node shared shapers update</p>

<p>Restriction for root node: cannot use any shared rate shapers.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid.
<br/>
<i>shared_shaper_id</i> Shared shaper ID. Needs to be valid.
<br/>
<i>add</i> Set to non-zero value to add this shared shaper to current node or to zero to delete this shared shaper from current node.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::shaper_shared_n_max</b></p> <h3>int rte_tm_node_stats_update (uint16_t port_id, uint32_t node_id, uint64_t stats_mask, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node enabled statistics counters update</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid.
<br/>
<i>stats_mask</i> Mask of statistics counter types to be enabled for the current node. This needs to be a subset of the statistics counter types available for the current node. Any statistics counter type not included in this set is to be disabled for the current node.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>enum <b>rte_tm_stats_type</b></p>
<p><b>RTE_TM_UPDATE_NODE_STATS</b></p> <h3>int rte_tm_node_wfq_weight_mode_update (uint16_t port_id, uint32_t node_id, int * wfq_weight_mode, uint32_t n_sp_priorities, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node WFQ weight mode update</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid non-leaf node ID.
<br/>
<i>wfq_weight_mode</i> WFQ weight mode for each SP priority. When NULL, it indicates that WFQ is to be used for all priorities. When non-NULL, it points to a pre-allocated array of <i>n_sp_priorities</i> values, with non-zero value for byte-mode and zero for packet-mode.
<br/>
<i>n_sp_priorities</i> Number of SP priorities.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p><b>RTE_TM_UPDATE_NODE_WFQ_WEIGHT_MODE</b></p>
<p><b>RTE_TM_UPDATE_NODE_N_SP_PRIORITIES</b></p> <h3>int rte_tm_node_cman_update (uint16_t port_id, uint32_t node_id, enum <b>rte_tm_cman_mode</b> cman, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node congestion management mode update</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid leaf node ID.
<br/>
<i>cman</i> Congestion management mode.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p><b>RTE_TM_UPDATE_NODE_CMAN</b></p> <h3>int rte_tm_node_wred_context_update (uint16_t port_id, uint32_t node_id, uint32_t wred_profile_id, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node private WRED context update</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid leaf node ID.
<br/>
<i>wred_profile_id</i> WRED profile ID for the private WRED context of the current node. Needs to be either valid WRED profile ID or RTE_TM_WRED_PROFILE_ID_NONE, with the latter disabling the private WRED context of the current node.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::cman_wred_context_private_n_max</b></p> <h3>int rte_tm_node_shared_wred_context_update (uint16_t port_id, uint32_t node_id, uint32_t shared_wred_context_id, int add, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node shared WRED context update</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid leaf node ID.
<br/>
<i>shared_wred_context_id</i> Shared WRED context ID. Needs to be valid.
<br/>
<i>add</i> Set to non-zero value to add this shared WRED context to current node or to zero to delete this shared WRED context from current node.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::cman_wred_context_shared_n_max</b></p> <h3>int rte_tm_node_stats_read (uint16_t port_id, uint32_t node_id, struct <b>rte_tm_node_stats</b> * stats, uint64_t * stats_mask, int clear, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager node statistics counters read</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>node_id</i> Node ID. Needs to be valid.
<br/>
<i>stats</i> When non-NULL, it contains the current value for the statistics counters enabled for the current node.
<br/>
<i>stats_mask</i> When non-NULL, it contains the mask of statistics counter types that are currently enabled for this node, indicating which of the counters retrieved with the <i>stats</i> structure are valid.
<br/>
<i>clear</i> When this parameter has a non-zero value, the statistics counters are cleared (i.e. set to zero) immediately after they have been read, otherwise the statistics counters are left untouched.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>enum <b>rte_tm_stats_type</b></p> <h3>int rte_tm_mark_vlan_dei (uint16_t port_id, int mark_green, int mark_yellow, int mark_red, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager packet marking - VLAN DEI (IEEE 802.1Q)</p>

<p>IEEE 802.1p maps the traffic class to the VLAN Priority Code Point (PCP) field (3 bits), while IEEE 802.1q maps the drop priority to the VLAN Drop Eligible Indicator (DEI) field (1 bit), which was previously named Canonical Format Indicator (CFI).</p>

<p>All VLAN frames of a given color get their DEI bit set if marking is enabled for this color; otherwise, their DEI bit is left as is (either set or not).</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mark_green</i> Set to non-zero value to enable marking of green packets and to zero to disable it.
<br/>
<i>mark_yellow</i> Set to non-zero value to enable marking of yellow packets and to zero to disable it.
<br/>
<i>mark_red</i> Set to non-zero value to enable marking of red packets and to zero to disable it.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::mark_vlan_dei_supported</b></p> <h3>int rte_tm_mark_ip_ecn (uint16_t port_id, int mark_green, int mark_yellow, int mark_red, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager packet marking - IPv4 / IPv6 ECN (IETF RFC 3168)</p>

<p>IETF RFCs 2474 and 3168 reorganize the IPv4 Type of Service (TOS) field (8 bits) and the IPv6 Traffic Class (TC) field (8 bits) into Differentiated Services Codepoint (DSCP) field (6 bits) and Explicit Congestion Notification (ECN) field (2 bits). The DSCP field is typically used to encode the traffic class and/or drop priority (RFC 2597), while the ECN field is used by RFC 3168 to implement a congestion notification mechanism to be leveraged by transport layer protocols such as TCP and SCTP that have congestion control mechanisms.</p>

<p>When congestion is experienced, as alternative to dropping the packet, routers can change the ECN field of input packets from 2'b01 or 2'b10 (values indicating that source endpoint is ECN-capable) to 2'b11 (meaning that congestion is experienced). The destination endpoint can use the ECN-Echo (ECE) TCP flag to relay the congestion indication back to the source endpoint, which acknowledges it back to the destination endpoint with the Congestion Window Reduced (CWR) TCP flag.</p>

<p>All IPv4/IPv6 packets of a given color with ECN set to 2’b01 or 2’b10 carrying TCP or SCTP have their ECN set to 2’b11 if the marking feature is enabled for the current color, otherwise the ECN field is left as is.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mark_green</i> Set to non-zero value to enable marking of green packets and to zero to disable it.
<br/>
<i>mark_yellow</i> Set to non-zero value to enable marking of yellow packets and to zero to disable it.
<br/>
<i>mark_red</i> Set to non-zero value to enable marking of red packets and to zero to disable it.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::mark_ip_ecn_tcp_supported</b></p>
<p>struct <b>rte_tm_capabilities::mark_ip_ecn_sctp_supported</b></p> <h3>int rte_tm_mark_ip_dscp (uint16_t port_id, int mark_green, int mark_yellow, int mark_red, struct <b>rte_tm_error</b> * error)</h3>
<p>Traffic manager packet marking - IPv4 / IPv6 DSCP (IETF RFC 2597)</p>

<p>IETF RFC 2597 maps the traffic class and the drop priority to the IPv4/IPv6 Differentiated Services Codepoint (DSCP) field (6 bits). Here are the DSCP values proposed by this RFC:</p>

<pre>                   Class 1    Class 2    Class 3    Class 4   </pre>

<pre>                 +----------+----------+----------+----------+</pre>

<pre>Low Drop Prec    |  001010  |  010010  |  011010  |  100010  |</pre>

<pre>Medium Drop Prec |  001100  |  010100  |  011100  |  100100  |</pre>

<pre>High Drop Prec   |  001110  |  010110  |  011110  |  100110  |</pre>

<pre>                 +----------+----------+----------+----------+</pre>
<p>There are 4 traffic classes (classes 1 .. 4) encoded by DSCP bits 1 and 2, as well as 3 drop priorities (low/medium/high) encoded by DSCP bits 3 and 4.</p>

<p>All IPv4/IPv6 packets have their color marked into DSCP bits 3 and 4 as follows: green mapped to Low Drop Precedence (2’b01), yellow to Medium (2’b10) and red to High (2’b11). Marking needs to be explicitly enabled for each color; when not enabled for a given color, the DSCP field of all packets with that color is left as is.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mark_green</i> Set to non-zero value to enable marking of green packets and to zero to disable it.
<br/>
<i>mark_yellow</i> Set to non-zero value to enable marking of yellow packets and to zero to disable it.
<br/>
<i>mark_red</i> Set to non-zero value to enable marking of red packets and to zero to disable it.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::mark_ip_dscp_supported</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
