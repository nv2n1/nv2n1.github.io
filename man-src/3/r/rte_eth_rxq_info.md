---
title: "rte_eth_rxq_info(3)"
name: "rte_eth_rxq_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_rxq_info/"
description: "rte_eth_rxq_info"
---

<p>rte_eth_rxq_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_mempool * mp struct rte_eth_rxconf conf uint8_t scattered_rx uint8_t queue_state uint16_t nb_desc uint16_t rx_buf_size uint8_t avail_thresh</p><h2>Detailed Description</h2>
<p>Ethernet device Rx queue information structure. Used to retrieve information about configured queue.</p>
<p>Definition at line <b>1894</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_mempool</b>* mp</h3>
<p>mempool used by that queue.</p>
<p>Definition at line <b>1895</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_rxconf</b> conf</h3>
<p>queue config parameters.</p>
<p>Definition at line <b>1896</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t scattered_rx</h3>
<p>scattered packets Rx supported.</p>
<p>Definition at line <b>1897</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t queue_state</h3>
<p>one of RTE_ETH_QUEUE_STATE_*.</p>
<p>Definition at line <b>1898</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t nb_desc</h3>
<p>configured number of RXDs.</p>
<p>Definition at line <b>1899</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t rx_buf_size</h3>
<p>hardware receive buffer size.</p>
<p>Definition at line <b>1900</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t avail_thresh</h3>
<p>Available Rx descriptors threshold defined as percentage of Rx queue size. If number of available descriptors is lower, the event RTE_ETH_EVENT_RX_AVAIL_THESH is generated. Value 0 means that the threshold monitoring is disabled.</p>
<p>Definition at line <b>1907</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
