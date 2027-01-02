---
title: "rte_tm_wred_params(3)"
name: "rte_tm_wred_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tm_wred_params/"
description: "rte_tm_wred_params"
---

<p>rte_tm_wred_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_tm.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_tm_red_params red_params [RTE_COLORS] int packet_mode</p><h2>Detailed Description</h2>
<p>Weighted RED (WRED) profile</p>

<p>Multiple WRED contexts can share the same WRED profile. Each leaf node with WRED enabled as its congestion management mode has zero or one private WRED context (only one leaf node using it) and/or zero, one or several shared WRED contexts (multiple leaf nodes use the same WRED context). A private WRED context is used to perform congestion management for a single leaf node, while a shared WRED context is used to perform congestion management for a group of leaf nodes.</p>

<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::cman_wred_packet_mode_supported</b></p>
<p>struct <b>rte_tm_capabilities::cman_wred_byte_mode_supported</b></p> <p>Definition at line <b>994</b> of file <b>rte_tm.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_tm_red_params</b> red_params[<b>RTE_COLORS</b>]</h3>
<p>One set of RED parameters per packet color</p>
<p>Definition at line <b>996</b> of file <b>rte_tm.h</b>.</p> <h3>int packet_mode</h3>
<p>When non-zero, the <i>min_th</i> and <i>max_th</i> thresholds are specified in packets (WRED packet mode). When zero, the <i>min_th</i> and <i>max_th</i> thresholds are specified in bytes (WRED byte mode)</p>
<p>Definition at line <b>1002</b> of file <b>rte_tm.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
