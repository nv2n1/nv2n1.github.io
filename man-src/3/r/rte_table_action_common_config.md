---
title: "rte_table_action_common_config(3)"
name: "rte_table_action_common_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_common_config/"
description: "rte_table_action_common_config"
---

<p>rte_table_action_common_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>int ip_version uint32_t ip_offset</p><h2>Detailed Description</h2>
<p>Common action configuration (per table action profile).</p>
<p>Definition at line <b>109</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>int ip_version</h3>
<p>Input packet Internet Protocol (IP) version. Non-zero for IPv4, zero for IPv6.</p>
<p>Definition at line <b>113</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t ip_offset</h3>
<p>IP header offset within the input packet buffer. Offset 0 points to the first byte of the MBUF structure.</p>
<p>Definition at line <b>118</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
