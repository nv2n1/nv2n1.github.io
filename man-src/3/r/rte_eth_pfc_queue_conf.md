---
title: "rte_eth_pfc_queue_conf(3)"
name: "rte_eth_pfc_queue_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_pfc_queue_conf/"
description: "rte_eth_pfc_queue_conf"
---

<p>rte_eth_pfc_queue_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_eth_fc_mode mode</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>A structure used to configure Ethernet priority flow control parameters for ethdev queues.</p>

<p>rte_eth_pfc_queue_conf::rx_pause structure shall be used to configure given tx_qid with corresponding tc. When ethdev device receives PFC frame with rte_eth_pfc_queue_conf::rx_pause::tc, traffic will be paused on rte_eth_pfc_queue_conf::rx_pause::tx_qid for that tc.</p>

<p>rte_eth_pfc_queue_conf::tx_pause structure shall be used to configure given rx_qid. When rx_qid is congested, PFC frames are generated with rte_eth_pfc_queue_conf::rx_pause::tc and rte_eth_pfc_queue_conf::rx_pause::pause_time to the peer.</p>
<p>Definition at line <b>1460</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_eth_fc_mode</b> mode</h3>
<p>Link flow control mode</p>
<p>Definition at line <b>1461</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t tx_qid</h3>
<p>Tx queue ID</p>
<p>Definition at line <b>1464</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t tc</h3>
<p>Traffic class as per PFC (802.1Qbb) spec. The value must be in the range [0, rte_eth_pfc_queue_info::tx_max - 1]</p>
<p>Definition at line <b>1468</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t pause_time</h3>
<p>Pause quota in the Pause frame</p>
<p>Definition at line <b>1472</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t rx_qid</h3>
<p>Rx queue ID</p>
<p>Definition at line <b>1473</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
