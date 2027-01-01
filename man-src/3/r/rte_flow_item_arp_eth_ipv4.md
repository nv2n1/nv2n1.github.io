---
title: "rte_flow_item_arp_eth_ipv4(3)"
name: "rte_flow_item_arp_eth_ipv4"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_arp_eth_ipv4/"
description: "rte_flow_item_arp_eth_ipv4"
---

<p>rte_flow_item_arp_eth_ipv4</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h2>Detailed Description</h2>
<p>RTE_FLOW_ITEM_TYPE_ARP_ETH_IPV4</p>

<p>Matches an ARP header for Ethernet/IPv4.</p>
<p>Definition at line <b>1394</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> hrd</h3>
<p>Hardware type, normally 1.</p>
<p>Definition at line <b>1401</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> pro</h3>
<p>Protocol type, normally 0x0800.</p>
<p>Definition at line <b>1402</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t hln</h3>
<p>Hardware address length, normally 6.</p>
<p>Definition at line <b>1403</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t pln</h3>
<p>Protocol address length, normally 4.</p>
<p>Definition at line <b>1404</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be16_t</b> op</h3>
<p>Opcode (1 for request, 2 for reply).</p>
<p>Definition at line <b>1405</b> of file <b>rte_flow.h</b>.</p> <h3>struct rte_ether_addr sha</h3>
<p>Sender hardware address.</p>
<p>Definition at line <b>1406</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be32_t</b> spa</h3>
<p>Sender IPv4 address.</p>
<p>Definition at line <b>1407</b> of file <b>rte_flow.h</b>.</p> <h3>struct rte_ether_addr tha</h3>
<p>Target hardware address.</p>
<p>Definition at line <b>1408</b> of file <b>rte_flow.h</b>.</p> <h3><b>rte_be32_t</b> tpa</h3>
<p>Target IPv4 address.</p>
<p>Definition at line <b>1409</b> of file <b>rte_flow.h</b>.</p> <h3>struct rte_arp_hdr hdr</h3>
<p>ARP header definition.</p>
<p>Definition at line <b>1411</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
