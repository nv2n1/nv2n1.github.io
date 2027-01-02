---
title: "rte_table_action_ttl_params(3)"
name: "rte_table_action_ttl_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_ttl_params/"
description: "rte_table_action_ttl_params"
---

<p>rte_table_action_ttl_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>int decrement</p><h2>Detailed Description</h2>
<p>TTL action parameters (per table rule).</p>
<p>Definition at line <b>630</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>int decrement</h3>
<p>When non-zero, decrement the IPv4 TTL field and update the checksum field, or decrement the IPv6 HL field. When zero, the IPv4 TTL field or the IPv6 HL field is not changed.</p>
<p>Definition at line <b>635</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
