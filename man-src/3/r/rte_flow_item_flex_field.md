---
title: "rte_flow_item_flex_field(3)"
name: "rte_flow_item_flex_field"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_flex_field/"
description: "rte_flow_item_flex_field"
---

<p>rte_flow_item_flex_field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_flow_item_flex_field_mode field_mode uint32_t field_size int32_t field_base uint32_t offset_base uint32_t offset_mask int32_t offset_shift uint32_t field_id:16 uint32_t reserved:16</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>Definition at line <b>2225</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_flow_item_flex_field_mode</b> field_mode</h3>
<p>Defines how match field offset is calculated over the packet.</p>
<p>Definition at line <b>2227</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t field_size</h3>
<p>Field size in bits.</p>
<p>Definition at line <b>2228</b> of file <b>rte_flow.h</b>.</p> <h3>int32_t field_base</h3>
<p>Field offset in bits.</p>
<p>Definition at line <b>2229</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t offset_base</h3>
<p>Indirect offset field offset in bits.</p>
<p>Definition at line <b>2230</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t offset_mask</h3>
<p>Indirect offset field bit mask.</p>
<p>Definition at line <b>2231</b> of file <b>rte_flow.h</b>.</p> <h3>int32_t offset_shift</h3>
<p>Indirect offset multiply factor.</p>
<p>Definition at line <b>2232</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t field_id</h3>
<p>Device hint, for multiple items in flow.</p>
<p>Definition at line <b>2233</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved field.</p>
<p>Definition at line <b>2234</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
