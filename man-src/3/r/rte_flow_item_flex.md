---
title: "rte_flow_item_flex(3)"
name: "rte_flow_item_flex"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_flex/"
description: "rte_flow_item_flex"
---

<p>rte_flow_item_flex</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_flow_item_flex_handle * handle uint32_t length const uint8_t * pattern</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ITEM_TYPE_FLEX</p>

<p>Matches a specified set of fields within the network protocol header. Each field is presented as set of bits with specified width, and bit offset from the header beginning.</p>

<p>The pattern is concatenation of bit fields configured at item creation by <b>rte_flow_flex_item_create()</b>. At configuration the fields are presented by sample_data array.</p>

<p>This type does not support ranges (struct <b>rte_flow_item.last</b>).</p>
<p>Definition at line <b>2150</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_flow_item_flex_handle* handle</h3>
<p>Opaque item handle.</p>
<p>Definition at line <b>2151</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t length</h3>
<p>Pattern length in bytes.</p>
<p>Definition at line <b>2152</b> of file <b>rte_flow.h</b>.</p> <h3>const uint8_t* pattern</h3>
<p>Combined bitfields pattern to match.</p>
<p>Definition at line <b>2153</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
