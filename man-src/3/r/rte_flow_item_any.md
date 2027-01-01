---
title: "rte_flow_item_any(3)"
name: "rte_flow_item_any"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_any/"
description: "rte_flow_item_any"
---

<p>rte_flow_item_any</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t num</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_ANY</p>

<p>Matches any protocol in place of the current layer, a single ANY may also stand for several protocol layers.</p>

<p>This is usually specified as the first pattern item when looking for a protocol anywhere in a packet.</p>

<p>A zeroed mask stands for any number of layers.</p>
<p>Definition at line <b>792</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t num</h3>
<p>Number of layers covered.</p>
<p>Definition at line <b>793</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
