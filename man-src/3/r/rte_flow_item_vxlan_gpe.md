---
title: "rte_flow_item_vxlan_gpe(3)"
name: "rte_flow_item_vxlan_gpe"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_vxlan_gpe/"
description: "rte_flow_item_vxlan_gpe"
---

<p>rte_flow_item_vxlan_gpe</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h2>Detailed Description</h2>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>rte_flow_item_vxlan</b></p>
<p>RTE_FLOW_ITEM_TYPE_VXLAN_GPE (draft-ietf-nvo3-vxlan-gpe-05).</p>

<p>Matches a VXLAN-GPE header.</p>
<p>Definition at line <b>1360</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t flags</h3>
<p>Normally 0x0c (I and P flags).</p>
<p>Definition at line <b>1367</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t rsvd0[2]</h3>
<p>Reserved, normally 0x0000.</p>
<p>Definition at line <b>1368</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t protocol</h3>
<p>Protocol type.</p>
<p>Definition at line <b>1369</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t vni[3]</h3>
<p>VXLAN identifier.</p>
<p>Definition at line <b>1370</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t rsvd1</h3>
<p>Reserved, normally 0x00.</p>
<p>Definition at line <b>1371</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
