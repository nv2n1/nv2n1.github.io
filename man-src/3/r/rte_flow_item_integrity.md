---
title: "rte_flow_item_integrity(3)"
name: "rte_flow_item_integrity"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_integrity/"
description: "rte_flow_item_integrity"
---

<p>rte_flow_item_integrity</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t level</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ITEM_TYPE_INTEGRITY</p>

<p>Match on packet integrity check result.</p>
<p>Definition at line <b>1906</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t level</h3>
<p>Tunnel encapsulation level the item should apply to.</p>
<p><b>See also</b></p>
<p><b>rte_flow_action_rss</b></p>
<p>Definition at line <b>1910</b> of file <b>rte_flow.h</b>.</p> <h3>uint64_t packet_ok</h3>
<p>The packet is valid after passing all HW checks.</p>
<p>Definition at line <b>1915</b> of file <b>rte_flow.h</b>.</p> <h3>uint64_t l2_ok</h3>
<p>L2 layer is valid after passing all HW checks.</p>
<p>Definition at line <b>1917</b> of file <b>rte_flow.h</b>.</p> <h3>uint64_t l3_ok</h3>
<p>L3 layer is valid after passing all HW checks.</p>
<p>Definition at line <b>1919</b> of file <b>rte_flow.h</b>.</p> <h3>uint64_t l4_ok</h3>
<p>L4 layer is valid after passing all HW checks.</p>
<p>Definition at line <b>1921</b> of file <b>rte_flow.h</b>.</p> <h3>uint64_t l2_crc_ok</h3>
<p>L2 layer CRC is valid.</p>
<p>Definition at line <b>1923</b> of file <b>rte_flow.h</b>.</p> <h3>uint64_t ipv4_csum_ok</h3>
<p>IPv4 layer checksum is valid.</p>
<p>Definition at line <b>1925</b> of file <b>rte_flow.h</b>.</p> <h3>uint64_t l4_csum_ok</h3>
<p>L4 layer checksum is valid.</p>
<p>Definition at line <b>1927</b> of file <b>rte_flow.h</b>.</p> <h3>uint64_t l3_len_ok</h3>
<p>L3 length is smaller than frame length.</p>
<p>Definition at line <b>1929</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
