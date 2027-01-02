---
title: "rte_tm_node_capabilities(3)"
name: "rte_tm_node_capabilities"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tm_node_capabilities/"
description: "rte_tm_node_capabilities"
---

<p>rte_tm_node_capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_tm.h&gt;</code></pre><h3>Data Fields</h3><p>int shaper_private_supported int shaper_private_dual_rate_supported uint64_t shaper_private_rate_min uint64_t shaper_private_rate_max int shaper_private_packet_mode_supported int shaper_private_byte_mode_supported uint32_t shaper_shared_n_max int shaper_shared_packet_mode_supported int shaper_shared_byte_mode_supported uint64_t stats_mask</p><h2>Detailed Description</h2>
<p>Traffic manager node capabilities</p>
<p>Definition at line <b>796</b> of file <b>rte_tm.h</b>.</p> <h2>Field Documentation</h2> <h3>int shaper_private_supported</h3>
<p>Private shaper support for the current node.</p>
<p>Definition at line <b>798</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_private_dual_rate_supported</h3>
<p>Dual rate shaping support for private shaper of current node. Valid only when private shaper is supported by the current node.</p>
<p>Definition at line <b>803</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t shaper_private_rate_min</h3>
<p>Minimum committed/peak rate (bytes per second) for private shaper of current node. Valid only when private shaper is supported by the current node.</p>
<p>Definition at line <b>809</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t shaper_private_rate_max</h3>
<p>Maximum committed/peak rate (bytes per second) for private shaper of current node. Valid only when private shaper is supported by the current node.</p>
<p>Definition at line <b>815</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_private_packet_mode_supported</h3>
<p>Shaper private packet mode supported. When non-zero, this parameter indicates private shaper of current node can be configured with packet mode. When configured in packet mode, committed/peak rate provided is interpreted in packets per second.</p>
<p>Definition at line <b>822</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_private_byte_mode_supported</h3>
<p>Shaper private byte mode supported. When non-zero, this parameter indicates private shaper of current node can be configured with byte mode. When configured in byte mode, committed/peak rate provided is interpreted in bytes per second.</p>
<p>Definition at line <b>829</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t shaper_shared_n_max</h3>
<p>Maximum number of shared shapers the current node can be part of. The value of zero indicates that shared shapers are not supported by the current node.</p>
<p>Definition at line <b>835</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_shared_packet_mode_supported</h3>
<p>Shaper shared packet mode supported. When non-zero, this parameter indicates that current node can be part of shared shapers which work in packet mode.</p>
<p>Definition at line <b>841</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_shared_byte_mode_supported</h3>
<p>Shaper shared byte mode supported. When non-zero, this parameter indicates that current node can be part of shared shapers which work in byte mode.</p>
<p>Definition at line <b>847</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_n_children_max</h3>
<p>Maximum number of children nodes.</p>
<p>Definition at line <b>853</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_sp_n_priorities_max</h3>
<p>Maximum number of supported priority levels. The value of zero is invalid. The value of 1 indicates that only priority 0 is supported, which essentially means that Strict Priority (SP) algorithm is not supported.</p>
<p>Definition at line <b>861</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_wfq_n_children_per_group_max</h3>
<p>Maximum number of sibling nodes that can have the same priority at any given time, i.e. maximum size of the WFQ sibling node group. The value of zero is invalid. The value of 1 indicates that WFQ algorithm is not supported. The maximum value is <i>sched_n_children_max</i>.</p>
<p>Definition at line <b>870</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_wfq_n_groups_max</h3>
<p>Maximum number of priority levels that can have more than one child node at any given time, i.e. maximum number of WFQ sibling node groups that have two or more members. The value of zero states that WFQ algorithm is not supported. The value of 1 indicates that (<i>sched_sp_n_priorities_max</i> - 1) priority levels have at most one child node, so there can be only one priority level with two or more sibling nodes making up a WFQ group. The maximum value is: min(floor(<i>sched_n_children_max</i> / 2), <i>sched_sp_n_priorities_max</i>).</p>
<p>Definition at line <b>884</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_wfq_weight_max</h3>
<p>Maximum WFQ weight. The value of 1 indicates that all sibling nodes with same priority have the same WFQ weight, so WFQ is reduced to FQ.</p>
<p>Definition at line <b>890</b> of file <b>rte_tm.h</b>.</p> <h3>int sched_wfq_packet_mode_supported</h3>
<p>WFQ packet mode supported. When non-zero, this parameter indicates that current node supports packet mode for WFQ among its children. WFQ weights will be applied against packet count for scheduling children when configured appropriately.</p>
<p>Definition at line <b>898</b> of file <b>rte_tm.h</b>.</p> <h3>int sched_wfq_byte_mode_supported</h3>
<p>WFQ byte mode supported. When non-zero, this parameter indicates that current node supports byte mode for WFQ among its children. WFQ weights will be applied against bytes for scheduling children when configured appropriately.</p>
<p>Definition at line <b>906</b> of file <b>rte_tm.h</b>.</p> <h3>struct { ... } nonleaf</h3>
<p>Items valid only for non-leaf nodes.</p> <h3>int cman_wred_packet_mode_supported</h3>
<p>WRED packet mode support for current node.</p>
<p>Definition at line <b>913</b> of file <b>rte_tm.h</b>.</p> <h3>int cman_wred_byte_mode_supported</h3>
<p>WRED byte mode support for current node.</p>
<p>Definition at line <b>916</b> of file <b>rte_tm.h</b>.</p> <h3>int cman_head_drop_supported</h3>
<p>Head drop algorithm support for current node.</p>
<p>Definition at line <b>919</b> of file <b>rte_tm.h</b>.</p> <h3>int cman_wred_context_private_supported</h3>
<p>Private WRED context support for current node.</p>
<p>Definition at line <b>922</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t cman_wred_context_shared_n_max</h3>
<p>Maximum number of shared WRED contexts the current node can be part of. The value of zero indicates that shared WRED contexts are not supported by the current node.</p>
<p>Definition at line <b>929</b> of file <b>rte_tm.h</b>.</p> <h3>struct { ... } leaf</h3>
<p>Items valid only for leaf nodes.</p> <h3>uint64_t stats_mask</h3>
<p>Mask of statistics counter types supported by the current node.</p>
<p><b>See also</b></p>
<p>enum <b>rte_tm_stats_type</b></p>
<p>Definition at line <b>936</b> of file <b>rte_tm.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
