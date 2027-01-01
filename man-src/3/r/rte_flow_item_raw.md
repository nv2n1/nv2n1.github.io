---
title: "rte_flow_item_raw(3)"
name: "rte_flow_item_raw"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_raw/"
description: "rte_flow_item_raw"
---

<p>rte_flow_item_raw</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t relative:1 uint32_t search:1 uint32_t reserved:30 int32_t offset uint16_t limit uint16_t length const uint8_t * pattern</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_RAW</p>

<p>Matches a byte string of a given length at a given offset.</p>

<p>Offset is either absolute (using the start of the packet) or relative to the end of the previous matched item in the stack, in which case negative values are allowed.</p>

<p>If search is enabled, offset is used as the starting point. The search area can be delimited by setting limit to a nonzero value, which is the maximum number of bytes after offset where the pattern may start.</p>

<p>Matching a zero-length pattern is allowed, doing so resets the relative offset for subsequent items.</p>

<p>This type does not support ranges (struct <b>rte_flow_item.last</b>).</p>
<p>Definition at line <b>846</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t relative</h3>
<p>Look for pattern after the previous item.</p>
<p>Definition at line <b>847</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t search</h3>
<p>Search pattern from offset (see also limit).</p>
<p>Definition at line <b>848</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved, must be set to zero.</p>
<p>Definition at line <b>849</b> of file <b>rte_flow.h</b>.</p> <h3>int32_t offset</h3>
<p>Absolute or relative offset for pattern.</p>
<p>Definition at line <b>850</b> of file <b>rte_flow.h</b>.</p> <h3>uint16_t limit</h3>
<p>Search area limit for start of pattern.</p>
<p>Definition at line <b>851</b> of file <b>rte_flow.h</b>.</p> <h3>uint16_t length</h3>
<p>Pattern length.</p>
<p>Definition at line <b>852</b> of file <b>rte_flow.h</b>.</p> <h3>const uint8_t* pattern</h3>
<p>Byte string to look for.</p>
<p>Definition at line <b>853</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
