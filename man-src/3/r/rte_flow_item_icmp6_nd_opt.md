---
title: "rte_flow_item_icmp6_nd_opt(3)"
name: "rte_flow_item_icmp6_nd_opt"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_icmp6_nd_opt/"
description: "rte_flow_item_icmp6_nd_opt"
---

<p>rte_flow_item_icmp6_nd_opt</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t type uint8_t length</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT</p>

<p>Matches the presence of any ICMPv6 neighbor discovery option.</p>

<p>Normally preceded by any of:</p>

<ul> <li>RTE_FLOW_ITEM_TYPE_ICMP6_ND_NA</li> <li>RTE_FLOW_ITEM_TYPE_ICMP6_ND_NS</li> <li>RTE_FLOW_ITEM_TYPE_ICMP6_ND_OPT</li>
</ul>
<p>Definition at line <b>1548</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t type</h3>
<p>ND option type.</p>
<p>Definition at line <b>1549</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t length</h3>
<p>ND option length.</p>
<p>Definition at line <b>1550</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
