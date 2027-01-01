---
title: "rte_flow_item_geneve(3)"
name: "rte_flow_item_geneve"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_geneve/"
description: "rte_flow_item_geneve"
---

<p>rte_flow_item_geneve</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>rte_be16_t ver_opt_len_o_c_rsvd0 rte_be16_t protocol uint8_t vni [3] uint8_t rsvd1</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_GENEVE.</p>

<p>Matches a GENEVE header.</p>
<p>Definition at line <b>1334</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> ver_opt_len_o_c_rsvd0</h3>
<p>Version (2b), length of the options fields (6b), OAM packet (1b), critical options present (1b), reserved 0 (6b).</p>
<p>Definition at line <b>1339</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> protocol</h3>
<p>Protocol type.</p>
<p>Definition at line <b>1340</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t vni[3]</h3>
<p>Virtual Network Identifier.</p>
<p>Definition at line <b>1341</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t rsvd1</h3>
<p>Reserved, normally 0x00.</p>
<p>Definition at line <b>1342</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
