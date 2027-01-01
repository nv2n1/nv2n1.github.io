---
title: "rte_flow_item_icmp6_nd_opt_sla_eth(3)"
name: "rte_flow_item_icmp6_nd_opt_sla_eth"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_icmp6_nd_opt_sla_eth/"
description: "rte_flow_item_icmp6_nd_opt_sla_eth"
---

<p>rte_flow_item_icmp6_nd_opt_sla_eth</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t type uint8_t length struct rte_ether_addr sla</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT_SLA_ETH</p>

<p>Matches an ICMPv6 neighbor discovery source Ethernet link-layer address option.</p>

<p>Normally preceded by any of:</p>

<ul> <li>RTE_FLOW_ITEM_TYPE_ICMP6_ND_NA</li> <li>RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT</li>
</ul>
<p>Definition at line <b>1572</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t type</h3>
<p>ND option type, normally 1.</p>
<p>Definition at line <b>1573</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t length</h3>
<p>ND option length, normally 1.</p>
<p>Definition at line <b>1574</b> of file <b>rte_flow.h</b>.</p> <h3>struct rte_ether_addr sla</h3>
<p>Source Ethernet LLA.</p>
<p>Definition at line <b>1575</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
