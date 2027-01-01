---
title: "rte_flow_item_nvgre(3)"
name: "rte_flow_item_nvgre"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_nvgre/"
description: "rte_flow_item_nvgre"
---

<p>rte_flow_item_nvgre</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>rte_be16_t c_k_s_rsvd0_ver rte_be16_t protocol uint8_t tni [3] uint8_t flow_id</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_NVGRE.</p>

<p>Matches a NVGRE header.</p>
<p>Definition at line <b>1168</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> c_k_s_rsvd0_ver</h3>
<p>Checksum (1b), undefined (1b), key bit (1b), sequence number (1b), reserved 0 (9b), version (3b).</p>

<p>c_k_s_rsvd0_ver must have value 0x2000 according to RFC 7637.</p>
<p>Definition at line <b>1175</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> protocol</h3>
<p>Protocol type (0x6558).</p>
<p>Definition at line <b>1176</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t tni[3]</h3>
<p>Virtual subnet ID.</p>
<p>Definition at line <b>1177</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t flow_id</h3>
<p>Flow ID.</p>
<p>Definition at line <b>1178</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
