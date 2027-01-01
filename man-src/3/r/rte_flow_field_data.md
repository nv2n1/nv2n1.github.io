---
title: "rte_flow_field_data(3)"
name: "rte_flow_field_data"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_field_data/"
description: "rte_flow_field_data"
---

<p>rte_flow_field_data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_flow_field_id field</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice.</p>
<p>Packet header field descriptions, used by RTE_FLOW_ACTION_TYPE_MODIFY_FIELD and RTE_FLOW_ITEM_TYPE_COMPARE.</p>
<p>Definition at line <b>2449</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_flow_field_id</b> field</h3>
<p>Field or memory type ID.</p>
<p>Definition at line <b>2450</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t level</h3>
<p>Packet encapsulation level containing the field to modify.</p>

<dl> 
<dt>•</dt> 
<dd>0 requests the default behavior. Depending on the packet type, it can mean outermost, innermost or anything in between.  </dd>
</dl>
<p>It basically stands for the innermost encapsulation level. Modification can be performed according to PMD and device capabilities.</p>
<ul> <li>1 requests modification to be performed on the outermost packet encapsulation level.</li> <li>2 and subsequent values request modification to be performed on the specified inner packet encapsulation level, from outermost to innermost (lower to higher values).</li>
</ul>
<p>Values other than 0 are not necessarily supported.</p>

<p><b>Note</b></p>
<p>that for MPLS field, encapsulation level also include tunnel since MPLS may appear in outer, inner or tunnel.</p>
<p>Definition at line <b>2490</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t tag_index</h3>
<p>Tag index array inside encapsulation level. Used for VLAN, MPLS or TAG types.</p>
<p>Definition at line <b>2497</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t type</h3>
<p>Geneve option type.</p>
<p>Definition at line <b>2508</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> class_id</h3>
<p>Geneve option class.</p>
<p>Definition at line <b>2512</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t offset</h3>
<p>Number of bits to skip from a field.</p>
<p>Definition at line <b>2519</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t value[16]</h3>
<p>Immediate value for RTE_FLOW_FIELD_VALUE, presented in the same byte order and length as in relevant rte_flow_item_xxx. The immediate source bitfield offset is inherited from the destination's one.</p>
<p>Definition at line <b>2527</b> of file <b>rte_flow.h</b>.</p> <h3>void* pvalue</h3>
<p>Memory address for RTE_FLOW_FIELD_POINTER, memory layout should be the same as for relevant field in the rte_flow_item_xxx structure.</p>
<p>Definition at line <b>2533</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
