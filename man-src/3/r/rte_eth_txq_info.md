---
title: "rte_eth_txq_info(3)"
name: "rte_eth_txq_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_txq_info/"
description: "rte_eth_txq_info"
---

<p>rte_eth_txq_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_eth_txconf conf uint16_t nb_desc uint8_t queue_state</p><h2>Detailed Description</h2>
<p>Ethernet device Tx queue information structure. Used to retrieve information about configured queue.</p>
<p>Definition at line <b>1914</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_eth_txconf</b> conf</h3>
<p>queue config parameters.</p>
<p>Definition at line <b>1915</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t nb_desc</h3>
<p>configured number of TXDs.</p>
<p>Definition at line <b>1916</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t queue_state</h3>
<p>one of RTE_ETH_QUEUE_STATE_*.</p>
<p>Definition at line <b>1917</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
