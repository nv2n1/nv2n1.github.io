---
title: "rte_table_action_ipv6_header(3)"
name: "rte_table_action_ipv6_header"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_ipv6_header/"
description: "rte_table_action_ipv6_header"
---

<p>rte_table_action_ipv6_header</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_ipv6_addr sa struct rte_ipv6_addr da uint32_t flow_label uint8_t dscp uint8_t hop_limit</p><h2>Detailed Description</h2>
<p>Pre-computed IPv6 header fields for encapsulation action.</p>
<p>Definition at line <b>422</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_ipv6_addr</b> sa</h3>
<p>Source address.</p>
<p>Definition at line <b>423</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_ipv6_addr</b> da</h3>
<p>Destination address.</p>
<p>Definition at line <b>424</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t flow_label</h3>
<p>Flow label.</p>
<p>Definition at line <b>425</b> of file <b>rte_table_action.h</b>.</p> <h3>uint8_t dscp</h3>
<p>DiffServ Code Point (DSCP).</p>
<p>Definition at line <b>426</b> of file <b>rte_table_action.h</b>.</p> <h3>uint8_t hop_limit</h3>
<p>Hop Limit (HL).</p>
<p>Definition at line <b>427</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
