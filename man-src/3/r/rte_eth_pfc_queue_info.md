---
title: "rte_eth_pfc_queue_info(3)"
name: "rte_eth_pfc_queue_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_pfc_queue_info/"
description: "rte_eth_pfc_queue_info"
---

<p>rte_eth_pfc_queue_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t tc_max enum rte_eth_fc_mode mode_capa</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>A structure used to retrieve information of queue based PFC.</p>
<p>Definition at line <b>1434</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t tc_max</h3>
<p>Maximum supported traffic class as per PFC (802.1Qbb) specification.</p>
<p>Definition at line <b>1438</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_fc_mode</b> mode_capa</h3>
<p>PFC queue mode capabilities.</p>
<p>Definition at line <b>1440</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
