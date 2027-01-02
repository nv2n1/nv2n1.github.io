---
title: "rte_graph_feature_arc(3)"
name: "rte_graph_feature_arc"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_graph_feature_arc/"
description: "rte_graph_feature_arc"
---

<p>rte_graph_feature_arc</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_graph_feature_arc_worker.h&gt;</code></pre><h3>Public Member Functions</h3><p>STAILQ_HEAD (, rte_graph_feature_node_list) all_features</p><h3>Data Fields</h3><p>RTE_MARKER slow_path_variables char feature_arc_name [RTE_GRAPH_FEATURE_ARC_NAMELEN] uint32_t runtime_enabled_features uint16_t max_features rte_graph_feature_arc_t feature_arc_index void * feature_arc_main struct rte_node_register * start_node rte_node_process_t arc_start_process size_t arc_size rte_graph_feature_data_t * feature_data_by_index uint32_t feature_size uint64_t * feature_bit_mask_by_index RTE_MARKER fast_path_variables uint64_t fp_feature_enable_bitmask uint16_t num_added_features uint16_t max_indexes uint16_t fp_first_feature_offset uint16_t fp_feature_data_offset int mbuf_dyn_offset RTE_MARKER8 fp_arc_data</p><h2>Detailed Description</h2>
<p>rte_graph Feature arc object</p>

<p>Feature arc object holds control plane and fast path information for all features and all interface index information for steering packets across feature nodes</p>

<p>Within a feature arc, only RTE_GRAPH_FEATURE_MAX_PER_ARC features can be added. If more features needs to be added, another feature arc can be created</p>

<p>In fast path, <b>rte_graph_feature_arc_t</b> can be translated to (struct <b>rte_graph_feature_arc</b> *) via <b>rte_graph_feature_arc_get()</b>. Later is needed to add as an input argument to all fast path feature arc APIs</p>
<p>Definition at line <b>84</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h2>Member Function Documentation</h2> <h3>STAILQ_HEAD (rte_graph_feature_node_list )</h3>
<p>All feature lists</p> <h2>Field Documentation</h2> <h3><b>RTE_MARKER</b> slow_path_variables</h3>
<p>Slow path variables follows</p>
<p>Definition at line <b>86</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>char feature_arc_name[<b>RTE_GRAPH_FEATURE_ARC_NAMELEN</b>]</h3>
<p>feature arc name</p>
<p>Definition at line <b>92</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>uint32_t runtime_enabled_features</h3>
<p>control plane counter to track enabled features</p>
<p>Definition at line <b>95</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>uint16_t max_features</h3>
<p>maximum number of features supported by this arc Immutable during fast path</p>
<p>Definition at line <b>100</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3><b>rte_graph_feature_arc_t</b> feature_arc_index</h3>
<p>index in feature_arc_main</p>
<p>Definition at line <b>103</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>void* feature_arc_main</h3>
<p>Back pointer to feature_arc_main</p>
<p>Definition at line <b>106</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>struct <b>rte_node_register</b>* start_node</h3>
<p>Arc's start/end node</p>
<p>Definition at line <b>109</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3><b>rte_node_process_t</b> arc_start_process</h3>
<p>arc start process function</p>
<p>Definition at line <b>113</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>size_t arc_size</h3>
<p>total arc_size allocated</p>
<p>Definition at line <b>116</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3><b>rte_graph_feature_data_t</b>* feature_data_by_index</h3>
<p>slow path: feature data array maintained per [feature, index]</p>
<p>Definition at line <b>119</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>uint32_t feature_size</h3>
<p>Size of all feature data for each feature ALIGN(sizeof(struct rte_graph_feature_data) * arc-&gt;max_indexes) Not used in fastpath</p>
<p>Definition at line <b>126</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>uint64_t* feature_bit_mask_by_index</h3>
<p>Slow path bit mask per feature per index</p>
<p>Definition at line <b>129</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3><b>RTE_MARKER</b> fast_path_variables</h3>
<p>Cache aligned fast path variables</p>
<p>Definition at line <b>132</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>uint64_t fp_feature_enable_bitmask</h3>
<p>Quick fast path bitmask indicating if any feature enabled. Each bit corresponds to single feature. Helps in optimally process packets for the case when features are added but not enabled</p>
<p>Definition at line <b>139</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>uint16_t num_added_features</h3>
<p>Number of added features. &lt;= max_features</p>
<p>Definition at line <b>144</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>uint16_t max_indexes</h3>
<p>maximum number of index supported by this arc Immutable during fast path</p>
<p>Definition at line <b>148</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>uint16_t fp_first_feature_offset</h3>
<p>first feature offset in fast path Immutable during fast path</p>
<p>Definition at line <b>153</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>uint16_t fp_feature_data_offset</h3>
<p>arc + fp_feature_data_arr_offset Immutable during fast path</p>
<p>Definition at line <b>158</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>int mbuf_dyn_offset</h3>
<p>mbuf dynamic offset saved for faster access See <b>rte_graph_feature_arc_mbuf_dynfields_get()</b> for more details</p>
<p>Definition at line <b>164</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3><b>RTE_MARKER8</b> fp_arc_data</h3>
<p>Fast path arc data starts</p>
<p>Definition at line <b>205</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
