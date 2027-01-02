---
title: "rte_table_action_nat_params(3)"
name: "rte_table_action_nat_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_nat_params/"
description: "rte_table_action_nat_params"
---

<p>rte_table_action_nat_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>int ip_version union { uint32_t ipv4 struct rte_ipv6_addr ipv6 } addr uint16_t port</p><h2>Detailed Description</h2>
<p>NAT action parameters (per table rule).</p>
<p>Definition at line <b>591</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>int ip_version</h3>
<p>IP version for <i>addr</i>: non-zero for IPv4, zero for IPv6.</p>
<p>Definition at line <b>593</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t ipv4</h3>
<p>IPv4 address; only valid when <i>ip_version</i> is non-zero.</p>
<p>Definition at line <b>598</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_ipv6_addr</b> ipv6</h3>
<p>IPv6 address; only valid when <i>ip_version</i> is set to 0.</p>
<p>Definition at line <b>601</b> of file <b>rte_table_action.h</b>.</p> <h3>union { ... } addr</h3>
<p>IP address.</p> <h3>uint16_t port</h3>
<p>Port.</p>
<p>Definition at line <b>605</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
