---
title: "rte_flow_action_raw_decap(3)"
name: "rte_flow_action_raw_decap"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_raw_decap/"
description: "rte_flow_action_raw_decap"
---

<p>rte_flow_action_raw_decap</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t * data size_t size</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ACTION_TYPE_RAW_DECAP</p>

<p>Raw tunnel end-point decapsulation data definition.</p>

<p>The data holds the headers definitions to be removed from the packet. The data must start with ETH header up to the tunnel item header itself. When used right before RAW_DECAP (for encapsulating L3 tunnel type for example MPLSoGRE) the data will just hold layer 2 header.</p>

<p>size holds the number of bytes in data.</p>
<p>Definition at line <b>3781</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t* data</h3>
<p>Encapsulation data.</p>
<p>Definition at line <b>3782</b> of file <b>rte_flow.h</b>.</p> <h3>size_t size</h3>
<p>Size of data and preserve.</p>
<p>Definition at line <b>3783</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
