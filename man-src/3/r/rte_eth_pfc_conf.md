---
title: "rte_eth_pfc_conf(3)"
name: "rte_eth_pfc_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_pfc_conf/"
description: "rte_eth_pfc_conf"
---

<p>rte_eth_pfc_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_eth_fc_conf fc uint8_t priority</p><h2>Detailed Description</h2>
<p>A structure used to configure Ethernet priority flow control parameter. These parameters will be configured into the register of the NIC. Please refer to the corresponding data sheet for proper value.</p>
<p>Definition at line <b>1423</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_eth_fc_conf</b> fc</h3>
<p>General flow control parameter.</p>
<p>Definition at line <b>1424</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t priority</h3>
<p>VLAN User Priority.</p>
<p>Definition at line <b>1425</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
