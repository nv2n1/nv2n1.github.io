---
title: "rte_pmd_i40e_queue_region_conf(3)"
name: "rte_pmd_i40e_queue_region_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_i40e_queue_region_conf/"
description: "rte_pmd_i40e_queue_region_conf"
---

<p>rte_pmd_i40e_queue_region_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_i40e.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t region_id uint8_t hw_flowtype uint8_t queue_start_index uint8_t queue_num uint8_t user_priority</p><h2>Detailed Description</h2>
<p>Queue region related information.</p>
<p>Definition at line <b>186</b> of file <b>rte_pmd_i40e.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t region_id</h3>
<p>the region id for this configuration</p>
<p>Definition at line <b>188</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>uint8_t hw_flowtype</h3>
<p>the pctype or hardware flowtype of packet, the specific index for each type has been defined in file i40e_type.h as enum i40e_filter_pctype.</p>
<p>Definition at line <b>193</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>uint8_t queue_start_index</h3>
<p>the start queue index for this region</p>
<p>Definition at line <b>195</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>uint8_t queue_num</h3>
<p>the total queue number of this queue region</p>
<p>Definition at line <b>197</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>uint8_t user_priority</h3>
<p>the packet's user priority for this region</p>
<p>Definition at line <b>199</b> of file <b>rte_pmd_i40e.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
