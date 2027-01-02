---
title: "rte_tm_capabilities(3)"
name: "rte_tm_capabilities"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tm_capabilities/"
description: "rte_tm_capabilities"
---

<p>rte_tm_capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_tm.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t n_nodes_max uint32_t n_levels_max int non_leaf_nodes_identical int leaf_nodes_identical uint32_t shaper_n_max uint32_t shaper_private_n_max int shaper_private_dual_rate_n_max uint64_t shaper_private_rate_min uint64_t shaper_private_rate_max int shaper_private_packet_mode_supported int shaper_private_byte_mode_supported uint32_t shaper_shared_n_max uint32_t shaper_shared_n_nodes_per_shaper_max uint32_t shaper_shared_n_shapers_per_node_max uint32_t shaper_shared_dual_rate_n_max uint64_t shaper_shared_rate_min uint64_t shaper_shared_rate_max int shaper_shared_packet_mode_supported int shaper_shared_byte_mode_supported int shaper_pkt_length_adjust_min int shaper_pkt_length_adjust_max uint32_t sched_n_children_max uint32_t sched_sp_n_priorities_max uint32_t sched_wfq_n_children_per_group_max uint32_t sched_wfq_n_groups_max uint32_t sched_wfq_weight_max int sched_wfq_packet_mode_supported int sched_wfq_byte_mode_supported int cman_wred_packet_mode_supported int cman_wred_byte_mode_supported int cman_head_drop_supported uint32_t cman_wred_context_n_max uint32_t cman_wred_context_private_n_max uint32_t cman_wred_context_shared_n_max uint32_t cman_wred_context_shared_n_nodes_per_context_max uint32_t cman_wred_context_shared_n_contexts_per_node_max int mark_vlan_dei_supported [RTE_COLORS] int mark_ip_ecn_tcp_supported [RTE_COLORS] int mark_ip_ecn_sctp_supported [RTE_COLORS] int mark_ip_dscp_supported [RTE_COLORS] uint64_t dynamic_update_mask uint64_t stats_mask</p><h2>Detailed Description</h2>
<p>Traffic manager capabilities</p>
<p>Definition at line <b>199</b> of file <b>rte_tm.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t n_nodes_max</h3>
<p>Maximum number of nodes.</p>
<p>Definition at line <b>201</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t n_levels_max</h3>
<p>Maximum number of levels (i.e. number of nodes connecting the root node with any leaf node, including the root and the leaf).</p>
<p>Definition at line <b>206</b> of file <b>rte_tm.h</b>.</p> <h3>int non_leaf_nodes_identical</h3>
<p>When non-zero, this flag indicates that all the non-leaf nodes (with the exception of the root node) have identical capability set.</p>
<p>Definition at line <b>211</b> of file <b>rte_tm.h</b>.</p> <h3>int leaf_nodes_identical</h3>
<p>When non-zero, this flag indicates that all the leaf nodes have identical capability set.</p>
<p>Definition at line <b>216</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t shaper_n_max</h3>
<p>Maximum number of shapers, either private or shared. In case the implementation does not share any resources between private and shared shapers, it is typically equal to the sum of <i>shaper_private_n_max</i> and <i>shaper_shared_n_max</i>. The value of zero indicates that traffic shaping is not supported.</p>
<p>Definition at line <b>224</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t shaper_private_n_max</h3>
<p>Maximum number of private shapers. Indicates the maximum number of nodes that can concurrently have their private shaper enabled. The value of zero indicates that private shapers are not supported.</p>
<p>Definition at line <b>230</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_private_dual_rate_n_max</h3>
<p>Maximum number of private shapers that support dual rate shaping. Indicates the maximum number of nodes that can concurrently have their private shaper enabled with dual rate support. Only valid when private shapers are supported. The value of zero indicates that dual rate shaping is not available for private shapers. The maximum value is <i>shaper_private_n_max</i>.</p>
<p>Definition at line <b>239</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t shaper_private_rate_min</h3>
<p>Minimum committed/peak rate (bytes per second) for any private shaper. Valid only when private shapers are supported.</p>
<p>Definition at line <b>244</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t shaper_private_rate_max</h3>
<p>Maximum committed/peak rate (bytes per second) for any private shaper. Valid only when private shapers are supported.</p>
<p>Definition at line <b>249</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_private_packet_mode_supported</h3>
<p>Shaper private packet mode supported. When non-zero, this parameter indicates that there is at least one node that can be configured with packet mode in its private shaper. When shaper is configured in packet mode, committed/peak rate provided is interpreted in packets per second.</p>
<p>Definition at line <b>257</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_private_byte_mode_supported</h3>
<p>Shaper private byte mode supported. When non-zero, this parameter indicates that there is at least one node that can be configured with byte mode in its private shaper. When shaper is configured in byte mode, committed/peak rate provided is interpreted in bytes per second.</p>
<p>Definition at line <b>265</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t shaper_shared_n_max</h3>
<p>Maximum number of shared shapers. The value of zero indicates that shared shapers are not supported.</p>
<p>Definition at line <b>271</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t shaper_shared_n_nodes_per_shaper_max</h3>
<p>Maximum number of nodes that can share the same shared shaper. Only valid when shared shapers are supported.</p>
<p>Definition at line <b>276</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t shaper_shared_n_shapers_per_node_max</h3>
<p>Maximum number of shared shapers a node can be part of. This parameter indicates that there is at least one node that can be configured with this many shared shapers, which might not be true for all the nodes. Only valid when shared shapers are supported, in which case it ranges from 1 to <i>shaper_shared_n_max</i>.</p>
<p>Definition at line <b>284</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t shaper_shared_dual_rate_n_max</h3>
<p>Maximum number of shared shapers that can be configured with dual rate shaping. The value of zero indicates that dual rate shaping support is not available for shared shapers.</p>
<p>Definition at line <b>290</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t shaper_shared_rate_min</h3>
<p>Minimum committed/peak rate (bytes per second) for any shared shaper. Only valid when shared shapers are supported.</p>
<p>Definition at line <b>295</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t shaper_shared_rate_max</h3>
<p>Maximum committed/peak rate (bytes per second) for any shared shaper. Only valid when shared shapers are supported.</p>
<p>Definition at line <b>300</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_shared_packet_mode_supported</h3>
<p>Shaper shared packet mode supported. When non-zero, this parameter indicates a shared shaper can be configured with packet mode. When shared shaper is configured in packet mode, committed/peak rate provided is interpreted in packets per second.</p>
<p>Definition at line <b>307</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_shared_byte_mode_supported</h3>
<p>Shaper shared byte mode supported. When non-zero, this parameter indicates that a shared shaper can be configured with byte mode. When shared shaper is configured in byte mode, committed/peak rate provided is interpreted in bytes per second.</p>
<p>Definition at line <b>314</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_pkt_length_adjust_min</h3>
<p>Minimum value allowed for packet length adjustment for any private or shared shaper.</p>
<p>Definition at line <b>320</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_pkt_length_adjust_max</h3>
<p>Maximum value allowed for packet length adjustment for any private or shared shaper.</p>
<p>Definition at line <b>325</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_n_children_max</h3>
<p>Maximum number of children nodes. This parameter indicates that there is at least one non-leaf node that can be configured with this many children nodes, which might not be true for all the non-leaf nodes.</p>
<p>Definition at line <b>332</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_sp_n_priorities_max</h3>
<p>Maximum number of supported priority levels. This parameter indicates that there is at least one non-leaf node that can be configured with this many priority levels for managing its children nodes, which might not be true for all the non-leaf nodes. The value of zero is invalid. The value of 1 indicates that only priority 0 is supported, which essentially means that Strict Priority (SP) algorithm is not supported.</p>
<p>Definition at line <b>342</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_wfq_n_children_per_group_max</h3>
<p>Maximum number of sibling nodes that can have the same priority at any given time, i.e. maximum size of the WFQ sibling node group. This parameter indicates there is at least one non-leaf node that meets this condition, which might not be true for all the non-leaf nodes. The value of zero is invalid. The value of 1 indicates that WFQ algorithm is not supported. The maximum value is <i>sched_n_children_max</i>.</p>
<p>Definition at line <b>352</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_wfq_n_groups_max</h3>
<p>Maximum number of priority levels that can have more than one child node at any given time, i.e. maximum number of WFQ sibling node groups that have two or more members. This parameter indicates there is at least one non-leaf node that meets this condition, which might not be true for all the non-leaf nodes. The value of zero states that WFQ algorithm is not supported. The value of 1 indicates that (<i>sched_sp_n_priorities_max</i> - 1) priority levels have at most one child node, so there can be only one priority level with two or more sibling nodes making up a WFQ group. The maximum value is: min(floor(<i>sched_n_children_max</i> / 2), <i>sched_sp_n_priorities_max</i>).</p>
<p>Definition at line <b>365</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_wfq_weight_max</h3>
<p>Maximum WFQ weight. The value of 1 indicates that all sibling nodes with same priority have the same WFQ weight, so WFQ is reduced to FQ.</p>
<p>Definition at line <b>370</b> of file <b>rte_tm.h</b>.</p> <h3>int sched_wfq_packet_mode_supported</h3>
<p>WFQ packet mode supported. When non-zero, this parameter indicates that there is at least one non-leaf node that supports packet mode for WFQ among its children. WFQ weights will be applied against packet count for scheduling children when a non-leaf node is configured appropriately.</p>
<p>Definition at line <b>378</b> of file <b>rte_tm.h</b>.</p> <h3>int sched_wfq_byte_mode_supported</h3>
<p>WFQ byte mode supported. When non-zero, this parameter indicates that there is at least one non-leaf node that supports byte mode for WFQ among its children. WFQ weights will be applied against bytes for scheduling children when a non-leaf node is configured appropriately.</p>
<p>Definition at line <b>386</b> of file <b>rte_tm.h</b>.</p> <h3>int cman_wred_packet_mode_supported</h3>
<p>WRED packet mode support. When non-zero, this parameter indicates that there is at least one leaf node that supports the WRED packet mode, which might not be true for all the leaf nodes. In packet mode, the WRED thresholds specify the queue length in packets, as opposed to bytes.</p>
<p>Definition at line <b>394</b> of file <b>rte_tm.h</b>.</p> <h3>int cman_wred_byte_mode_supported</h3>
<p>WRED byte mode support. When non-zero, this parameter indicates that there is at least one leaf node that supports the WRED byte mode, which might not be true for all the leaf nodes. In byte mode, the WRED thresholds specify the queue length in bytes, as opposed to packets.</p>
<p>Definition at line <b>402</b> of file <b>rte_tm.h</b>.</p> <h3>int cman_head_drop_supported</h3>
<p>Head drop algorithm support. When non-zero, this parameter indicates that there is at least one leaf node that supports the head drop algorithm, which might not be true for all the leaf nodes.</p>
<p>Definition at line <b>408</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t cman_wred_context_n_max</h3>
<p>Maximum number of WRED contexts, either private or shared. In case the implementation does not share any resources between private and shared WRED contexts, it is typically equal to the sum of <i>cman_wred_context_private_n_max</i> and <i>cman_wred_context_shared_n_max</i>. The value of zero indicates that WRED is not supported.</p>
<p>Definition at line <b>417</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t cman_wred_context_private_n_max</h3>
<p>Maximum number of private WRED contexts. Indicates the maximum number of leaf nodes that can concurrently have their private WRED context enabled. The value of zero indicates that private WRED contexts are not supported.</p>
<p>Definition at line <b>424</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t cman_wred_context_shared_n_max</h3>
<p>Maximum number of shared WRED contexts. The value of zero indicates that shared WRED contexts are not supported.</p>
<p>Definition at line <b>429</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t cman_wred_context_shared_n_nodes_per_context_max</h3>
<p>Maximum number of leaf nodes that can share the same WRED context. Only valid when shared WRED contexts are supported.</p>
<p>Definition at line <b>434</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t cman_wred_context_shared_n_contexts_per_node_max</h3>
<p>Maximum number of shared WRED contexts a leaf node can be part of. This parameter indicates that there is at least one leaf node that can be configured with this many shared WRED contexts, which might not be true for all the leaf nodes. Only valid when shared WRED contexts are supported, in which case it ranges from 1 to <i>cman_wred_context_shared_n_max</i>.</p>
<p>Definition at line <b>443</b> of file <b>rte_tm.h</b>.</p> <h3>int mark_vlan_dei_supported[<b>RTE_COLORS</b>]</h3>
<p>Support for VLAN DEI packet marking (per color).</p>
<p>Definition at line <b>446</b> of file <b>rte_tm.h</b>.</p> <h3>int mark_ip_ecn_tcp_supported[<b>RTE_COLORS</b>]</h3>
<p>Support for IPv4/IPv6 ECN marking of TCP packets (per color).</p>
<p>Definition at line <b>449</b> of file <b>rte_tm.h</b>.</p> <h3>int mark_ip_ecn_sctp_supported[<b>RTE_COLORS</b>]</h3>
<p>Support for IPv4/IPv6 ECN marking of SCTP packets (per color).</p>
<p>Definition at line <b>452</b> of file <b>rte_tm.h</b>.</p> <h3>int mark_ip_dscp_supported[<b>RTE_COLORS</b>]</h3>
<p>Support for IPv4/IPv6 DSCP packet marking (per color).</p>
<p>Definition at line <b>455</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t dynamic_update_mask</h3>
<p>Set of supported dynamic update operations.</p>
<p><b>See also</b></p>
<p>enum <b>rte_tm_dynamic_update_type</b></p>
<p>Definition at line <b>460</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t stats_mask</h3>
<p>Set of supported statistics counter types.</p>
<p><b>See also</b></p>
<p>enum <b>rte_tm_stats_type</b></p>
<p>Definition at line <b>465</b> of file <b>rte_tm.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
