---
title: "rte_flow_item_mark(3)"
name: "rte_flow_item_mark"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_mark/"
description: "rte_flow_item_mark"
---

<p>rte_flow_item_mark</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t id</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ITEM_TYPE_MARK</p>

<p>Matches an arbitrary integer value which was set using the MARK action in a previously matched rule.</p>

<p>This item can only be specified once as a match criteria as the MARK action can only be specified once in a flow action.</p>

<p>This value is arbitrary and application-defined. Maximum allowed value depends on the underlying implementation.</p>

<p>Depending on the underlying implementation the MARK item may be supported on the physical device, with virtual groups in the PMD or not at all.</p>
<p>Definition at line <b>1745</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t id</h3>
<p>Integer value to match against.</p>
<p>Definition at line <b>1746</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
