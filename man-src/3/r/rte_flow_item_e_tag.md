---
title: "rte_flow_item_e_tag(3)"
name: "rte_flow_item_e_tag"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_e_tag/"
description: "rte_flow_item_e_tag"
---

<p>rte_flow_item_e_tag</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>rte_be16_t epcp_edei_in_ecid_b rte_be16_t rsvd_grp_ecid_b uint8_t in_ecid_e uint8_t ecid_e rte_be16_t inner_type</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_E_TAG.</p>

<p>Matches a E-tag header.</p>

<p>The corresponding standard outer EtherType (TPID) value is RTE_ETHER_TYPE_ETAG. It can be overridden by the preceding pattern item.</p>
<p>Definition at line <b>1143</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> epcp_edei_in_ecid_b</h3>
<p>E-Tag control information (E-TCI). E-PCP (3b), E-DEI (1b), ingress E-CID base (12b).</p>
<p>Definition at line <b>1148</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> rsvd_grp_ecid_b</h3>
<p>Reserved (2b), GRP (2b), E-CID base (12b).</p>
<p>Definition at line <b>1150</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t in_ecid_e</h3>
<p>Ingress E-CID ext.</p>
<p>Definition at line <b>1151</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t ecid_e</h3>
<p>E-CID ext.</p>
<p>Definition at line <b>1152</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> inner_type</h3>
<p>Inner EtherType or TPID.</p>
<p>Definition at line <b>1153</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
