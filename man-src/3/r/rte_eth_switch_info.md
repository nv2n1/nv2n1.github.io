---
title: "rte_eth_switch_info(3)"
name: "rte_eth_switch_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_switch_info/"
description: "rte_eth_switch_info"
---

<p>rte_eth_switch_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name uint16_t domain_id uint16_t port_id uint16_t rx_domain</p><h2>Detailed Description</h2>
<p>Ethernet device associated switch information</p>
<p>Definition at line <b>1731</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>switch name</p>
<p>Definition at line <b>1732</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t domain_id</h3>
<p>switch domain ID</p>
<p>Definition at line <b>1733</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t port_id</h3>
<p>Mapping to the devices physical switch port as enumerated from the perspective of the embedded interconnect/switch. For SR-IOV enabled device this may correspond to the VF_ID of each virtual function, but each driver should explicitly define the mapping of switch port identifier to that physical interconnect/switch</p>
<p>Definition at line <b>1741</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t rx_domain</h3>
<p>Shared Rx queue sub-domain boundary. Only ports in same Rx domain and switch domain can share Rx queue. Valid only if device advertised RTE_ETH_DEV_CAPA_RXQ_SHARE capability.</p>
<p>Definition at line <b>1747</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
