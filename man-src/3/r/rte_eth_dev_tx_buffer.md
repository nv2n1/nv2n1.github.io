---
title: "rte_eth_dev_tx_buffer(3)"
name: "rte_eth_dev_tx_buffer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_dev_tx_buffer/"
description: "rte_eth_dev_tx_buffer"
---

<p>rte_eth_dev_tx_buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t size uint16_t length struct rte_mbuf * pkts []</p><h2>Detailed Description</h2>
<p>Structure used to buffer packets for future Tx Used by APIs rte_eth_tx_buffer and rte_eth_tx_buffer_flush</p>
<p>Definition at line <b>3916</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t size</h3>
<p>Size of buffer for buffered Tx</p>
<p>Definition at line <b>3919</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t length</h3>
<p>Number of packets in the array</p>
<p>Definition at line <b>3920</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_mbuf</b>* pkts[]</h3>
<p>Pending packets to be sent on explicit flush or when full</p>
<p>Definition at line <b>3922</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
