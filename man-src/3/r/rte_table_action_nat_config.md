---
title: "rte_table_action_nat_config(3)"
name: "rte_table_action_nat_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_nat_config/"
description: "rte_table_action_nat_config"
---

<p>rte_table_action_nat_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>int source_nat uint8_t proto</p><h2>Detailed Description</h2>
<p>RTE_TABLE_ACTION_NAT NAT action configuration (per table action profile).</p>
<p>Definition at line <b>576</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>int source_nat</h3>
<p>When non-zero, the IP source address and L4 protocol source port are translated. When zero, the IP destination address and L4 protocol destination port are translated.</p>
<p>Definition at line <b>581</b> of file <b>rte_table_action.h</b>.</p> <h3>uint8_t proto</h3>
<p>Layer 4 protocol, for example TCP (0x06) or UDP (0x11). The checksum field is computed differently and placed at different header offset by each layer 4 protocol.</p>
<p>Definition at line <b>587</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
