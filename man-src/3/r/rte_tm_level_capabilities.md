---
title: "rte_tm_level_capabilities(3)"
name: "rte_tm_level_capabilities"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tm_level_capabilities/"
description: "rte_tm_level_capabilities"
---

<p>rte_tm_level_capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_tm.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t n_nodes_max uint32_t n_nodes_nonleaf_max uint32_t n_nodes_leaf_max int non_leaf_nodes_identical int leaf_nodes_identical</p><h2>Detailed Description</h2>
<p>Traffic manager level capabilities</p>
<p>Definition at line <b>471</b> of file <b>rte_tm.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t n_nodes_max</h3>
<p>Maximum number of nodes for the current hierarchy level.</p>
<p>Definition at line <b>473</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t n_nodes_nonleaf_max</h3>
<p>Maximum number of non-leaf nodes for the current hierarchy level. The value of 0 indicates that current level only supports leaf nodes. The maximum value is <i>n_nodes_max</i>.</p>
<p>Definition at line <b>479</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t n_nodes_leaf_max</h3>
<p>Maximum number of leaf nodes for the current hierarchy level. The value of 0 indicates that current level only supports non-leaf nodes. The maximum value is <i>n_nodes_max</i>.</p>
<p>Definition at line <b>485</b> of file <b>rte_tm.h</b>.</p> <h3>int non_leaf_nodes_identical</h3>
<p>When non-zero, this flag indicates that all the non-leaf nodes on this level have identical capability set. Valid only when <i>n_nodes_nonleaf_max</i> is non-zero.</p>
<p>Definition at line <b>491</b> of file <b>rte_tm.h</b>.</p> <h3>int leaf_nodes_identical</h3>
<p>When non-zero, this flag indicates that all the leaf nodes on this level have identical capability set. Valid only when <i>n_nodes_leaf_max</i> is non-zero.</p>
<p>Definition at line <b>497</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_private_supported</h3>
<p>Private shaper support. When non-zero, it indicates there is at least one non-leaf node on this level with private shaper support, which may not be the case for all the non-leaf nodes on this level.</p>

<p>Private shaper support. When non-zero, it indicates there is at least one leaf node on this level with private shaper support, which may not be the case for all the leaf nodes on this level.</p>
<p>Definition at line <b>507</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_private_dual_rate_supported</h3>
<p>Dual rate support for private shaper. Valid only when private shaper is supported for the non-leaf nodes on the current level. When non-zero, it indicates there is at least one non-leaf node on this level with dual rate private shaper support, which may not be the case for all the non-leaf nodes on this level.</p>

<p>Dual rate support for private shaper. Valid only when private shaper is supported for the leaf nodes on this level. When non-zero, it indicates there is at least one leaf node on this level with dual rate private shaper support, which may not be the case for all the leaf nodes on this level.</p>
<p>Definition at line <b>517</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t shaper_private_rate_min</h3>
<p>Minimum committed/peak rate (bytes per second) for private shapers of the non-leaf nodes of this level. Valid only when private shaper is supported on this level.</p>

<p>Minimum committed/peak rate (bytes per second) for private shapers of the leaf nodes of this level. Valid only when private shaper is supported for the leaf nodes on this level.</p>
<p>Definition at line <b>524</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t shaper_private_rate_max</h3>
<p>Maximum committed/peak rate (bytes per second) for private shapers of the non-leaf nodes on this level. Valid only when private shaper is supported on this level.</p>

<p>Maximum committed/peak rate (bytes per second) for private shapers of the leaf nodes on this level. Valid only when private shaper is supported for the leaf nodes on this level.</p>
<p>Definition at line <b>531</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_private_packet_mode_supported</h3>
<p>Shaper private packet mode supported. When non-zero, this parameter indicates there is at least one non-leaf node at this level that can be configured with packet mode in its private shaper. When private shaper is configured in packet mode, committed/peak rate provided is interpreted in packets per second.</p>

<p>Shaper private packet mode supported. When non-zero, this parameter indicates there is at least one leaf node at this level that can be configured with packet mode in its private shaper. When private shaper is configured in packet mode, committed/peak rate provided is interpreted in packets per second.</p>
<p>Definition at line <b>540</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_private_byte_mode_supported</h3>
<p>Shaper private byte mode supported. When non-zero, this parameter indicates there is at least one non-leaf node at this level that can be configured with byte mode in its private shaper. When private shaper is configured in byte mode, committed/peak rate provided is interpreted in bytes per second.</p>

<p>Shaper private byte mode supported. When non-zero, this parameter indicates there is at least one leaf node at this level that can be configured with byte mode in its private shaper. When private shaper is configured in byte mode, committed/peak rate provided is interpreted in bytes per second.</p>
<p>Definition at line <b>549</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t shaper_shared_n_max</h3>
<p>Maximum number of shared shapers that any non-leaf node on this level can be part of. The value of zero indicates that shared shapers are not supported by the non-leaf nodes on this level. When non-zero, it indicates there is at least one non-leaf node on this level that meets this condition, which may not be the case for all the non-leaf nodes on this level.</p>

<p>Maximum number of shared shapers that any leaf node on this level can be part of. The value of zero indicates that shared shapers are not supported by the leaf nodes on this level. When non-zero, it indicates there is at least one leaf node on this level that meets this condition, which may not be the case for all the leaf nodes on this level.</p>
<p>Definition at line <b>559</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_shared_packet_mode_supported</h3>
<p>Shaper shared packet mode supported. When non-zero, this parameter indicates that there is at least one non-leaf node on this level that can be part of shared shapers which work in packet mode.</p>

<p>Shaper shared packet mode supported. When non-zero, this parameter indicates that there is at least one leaf node on this level that can be part of shared shapers which work in packet mode.</p>
<p>Definition at line <b>566</b> of file <b>rte_tm.h</b>.</p> <h3>int shaper_shared_byte_mode_supported</h3>
<p>Shaper shared byte mode supported. When non-zero, this parameter indicates that there is at least one non-leaf node on this level that can be part of shared shapers which work in byte mode.</p>

<p>Shaper shared byte mode supported. When non-zero, this parameter indicates that there is at least one leaf node on this level that can be part of shared shapers which work in byte mode.</p>
<p>Definition at line <b>573</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_n_children_max</h3>
<p>Maximum number of children nodes. This parameter indicates that there is at least one non-leaf node on this level that can be configured with this many children nodes, which might not be true for all the non-leaf nodes on this level.</p>
<p>Definition at line <b>581</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_sp_n_priorities_max</h3>
<p>Maximum number of supported priority levels. This parameter indicates that there is at least one non-leaf node on this level that can be configured with this many priority levels for managing its children nodes, which might not be true for all the non-leaf nodes on this level. The value of zero is invalid. The value of 1 indicates that only priority 0 is supported, which essentially means that Strict Priority (SP) algorithm is not supported on this level.</p>
<p>Definition at line <b>594</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_wfq_n_children_per_group_max</h3>
<p>Maximum number of sibling nodes that can have the same priority at any given time, i.e. maximum size of the WFQ sibling node group. This parameter indicates there is at least one non-leaf node on this level that meets this condition, which may not be true for all the non-leaf nodes on this level. The value of zero is invalid. The value of 1 indicates that WFQ algorithm is not supported on this level. The maximum value is <i>sched_n_children_max</i>.</p>
<p>Definition at line <b>606</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_wfq_n_groups_max</h3>
<p>Maximum number of priority levels that can have more than one child node at any given time, i.e. maximum number of WFQ sibling node groups that have two or more members. This parameter indicates there is at least one non-leaf node on this level that meets this condition, which might not be true for all the non-leaf nodes. The value of zero states that WFQ algorithm is not supported on this level. The value of 1 indicates that (<i>sched_sp_n_priorities_max</i> - 1) priority levels on this level have at most one child node, so there can be only one priority level with two or more sibling nodes making up a WFQ group on this level. The maximum value is: min(floor(<i>sched_n_children_max</i> / 2), <i>sched_sp_n_priorities_max</i>).</p>
<p>Definition at line <b>625</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t sched_wfq_weight_max</h3>
<p>Maximum WFQ weight. The value of 1 indicates that all sibling nodes on this level with same priority have the same WFQ weight, so on this level WFQ is reduced to FQ.</p>
<p>Definition at line <b>632</b> of file <b>rte_tm.h</b>.</p> <h3>int sched_wfq_packet_mode_supported</h3>
<p>WFQ packet mode supported. When non-zero, this parameter indicates that there is at least one non-leaf node at this level that supports packet mode for WFQ among its children. WFQ weights will be applied against packet count for scheduling children when a non-leaf node is configured appropriately.</p>
<p>Definition at line <b>642</b> of file <b>rte_tm.h</b>.</p> <h3>int sched_wfq_byte_mode_supported</h3>
<p>WFQ byte mode supported. When non-zero, this parameter indicates that there is at least one non-leaf node at this level that supports byte mode for WFQ among its children. WFQ weights will be applied against bytes for scheduling children when a non-leaf node is configured appropriately.</p>
<p>Definition at line <b>651</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t stats_mask</h3>
<p>Mask of statistics counter types supported by the non-leaf nodes on this level. Every supported statistics counter type is supported by at least one non-leaf node on this level, which may not be true for all the non-leaf nodes on this level.</p>
<p><b>See also</b></p>
<p>enum <b>rte_tm_stats_type</b></p>
<p>Mask of statistics counter types supported by the leaf nodes on this level. Every supported statistics counter type is supported by at least one leaf node on this level, which may not be true for all the leaf nodes on this level.</p>
<p><b>See also</b></p>
<p>enum <b>rte_tm_stats_type</b></p>
<p>Definition at line <b>660</b> of file <b>rte_tm.h</b>.</p> <h3>struct { ... } nonleaf</h3>
<p>Items valid only for the non-leaf nodes on this level.</p> <h3>int cman_wred_packet_mode_supported</h3>
<p>WRED packet mode support. When non-zero, this parameter indicates that there is at least one leaf node on this level that supports the WRED packet mode, which might not be true for all the leaf nodes. In packet mode, the WRED thresholds specify the queue length in packets, as opposed to bytes.</p>
<p>Definition at line <b>744</b> of file <b>rte_tm.h</b>.</p> <h3>int cman_wred_byte_mode_supported</h3>
<p>WRED byte mode support. When non-zero, this parameter indicates that there is at least one leaf node on this level that supports the WRED byte mode, which might not be true for all the leaf nodes. In byte mode, the WRED thresholds specify the queue length in bytes, as opposed to packets.</p>
<p>Definition at line <b>753</b> of file <b>rte_tm.h</b>.</p> <h3>int cman_head_drop_supported</h3>
<p>Head drop algorithm support. When non-zero, this parameter indicates that there is at least one leaf node on this level that supports the head drop algorithm, which might not be true for all the leaf nodes on this level.</p>
<p>Definition at line <b>761</b> of file <b>rte_tm.h</b>.</p> <h3>int cman_wred_context_private_supported</h3>
<p>Private WRED context support. When non-zero, it indicates there is at least one node on this level with private WRED context support, which may not be true for all the leaf nodes on this level.</p>
<p>Definition at line <b>768</b> of file <b>rte_tm.h</b>.</p> <h3>uint32_t cman_wred_context_shared_n_max</h3>
<p>Maximum number of shared WRED contexts that any leaf node on this level can be part of. The value of zero indicates that shared WRED contexts are not supported by the leaf nodes on this level. When non-zero, it indicates there is at least one leaf node on this level that meets this condition, which may not be the case for all the leaf nodes on this level.</p>
<p>Definition at line <b>779</b> of file <b>rte_tm.h</b>.</p> <h3>struct { ... } leaf</h3>
<p>Items valid only for the leaf nodes on this level.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
