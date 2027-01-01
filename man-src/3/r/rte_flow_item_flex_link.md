---
title: "rte_flow_item_flex_link(3)"
name: "rte_flow_item_flex_link"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_flex_link/"
description: "rte_flow_item_flex_link"
---

<p>rte_flow_item_flex_link</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_flow_item item uint32_t next</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>Definition at line <b>2241</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_flow_item</b> item</h3>
<p>Preceding/following header. The item type must be always provided. For preceding one item must specify the header value/mask to match for the link be taken and start the flex item header parsing.</p>
<p>Definition at line <b>2247</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t next</h3>
<p>Next field value to match to continue with one of the configured next protocols.</p>
<p>Definition at line <b>2252</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
