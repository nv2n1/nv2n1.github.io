---
title: "rte_flow_desc(3)"
name: "rte_flow_desc"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_desc/"
description: "rte_flow_desc"
---

<p>rte_flow_desc</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>size_t size struct rte_flow_attr attr struct rte_flow_item * items struct rte_flow_action * actions uint8_t data []</p><h2>Detailed Description</h2>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>rte_flow_copy()</b></p>
<p>Definition at line <b>4876</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>size_t size</h3>
<p>Allocated space including data[].</p>
<p>Definition at line <b>4877</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_flow_attr</b> attr</h3>
<p>Attributes.</p>
<p>Definition at line <b>4878</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_flow_item</b>* items</h3>
<p>Items.</p>
<p>Definition at line <b>4879</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_flow_action</b>* actions</h3>
<p>Actions.</p>
<p>Definition at line <b>4880</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t data[]</h3>
<p>Storage for items/actions.</p>
<p>Definition at line <b>4881</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
