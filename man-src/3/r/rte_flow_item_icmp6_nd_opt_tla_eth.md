---
title: "rte_flow_item_icmp6_nd_opt_tla_eth(3)"
name: "rte_flow_item_icmp6_nd_opt_tla_eth"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_icmp6_nd_opt_tla_eth/"
description: "rte_flow_item_icmp6_nd_opt_tla_eth"
---

<p>rte_flow_item_icmp6_nd_opt_tla_eth</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t type uint8_t length struct rte_ether_addr tla</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT_TLA_ETH</p>

<p>Matches an ICMPv6 neighbor discovery target Ethernet link-layer address option.</p>

<p>Normally preceded by any of:</p>

<ul> <li>RTE_FLOW_ITEM_TYPE_ICMP6_ND_NS</li> <li>RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT</li>
</ul>
<p>Definition at line <b>1597</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t type</h3>
<p>ND option type, normally 2.</p>
<p>Definition at line <b>1598</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t length</h3>
<p>ND option length, normally 1.</p>
<p>Definition at line <b>1599</b> of file <b>rte_flow.h</b>.</p> <h3>struct rte_ether_addr tla</h3>
<p>Target Ethernet LLA.</p>
<p>Definition at line <b>1600</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
