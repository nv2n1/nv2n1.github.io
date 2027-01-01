---
title: "rte_eth_txconf(3)"
name: "rte_eth_txconf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_txconf/"
description: "rte_eth_txconf"
---

<p>rte_eth_txconf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_eth_thresh tx_thresh uint16_t tx_rs_thresh uint16_t tx_free_thresh uint8_t tx_deferred_start uint64_t offloads uint64_t reserved_64s [2] void * reserved_ptrs [2]</p><h2>Detailed Description</h2>
<p>A structure used to configure a Tx ring of an Ethernet port.</p>
<p>Definition at line <b>1214</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_eth_thresh</b> tx_thresh</h3>
<p>Tx ring threshold registers.</p>
<p>Definition at line <b>1215</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t tx_rs_thresh</h3>
<p>Drives the setting of RS bit on TXDs.</p>
<p>Definition at line <b>1216</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t tx_free_thresh</h3>
<p>Start freeing Tx buffers if there are less free descriptors than this value.</p>
<p>Definition at line <b>1217</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t tx_deferred_start</h3>
<p>Do not start queue with <b>rte_eth_dev_start()</b>.</p>
<p>Definition at line <b>1220</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t offloads</h3>
<p>Per-queue Tx offloads to be set using RTE_ETH_TX_OFFLOAD_* flags. Only offloads set on tx_queue_offload_capa or tx_offload_capa fields on <b>rte_eth_dev_info</b> structure are allowed to be set.</p>
<p>Definition at line <b>1226</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t reserved_64s[2]</h3>
<p>Reserved for future fields</p>
<p>Definition at line <b>1228</b> of file <b>rte_ethdev.h</b>.</p> <h3>void* reserved_ptrs[2]</h3>
<p>Reserved for future fields</p>
<p>Definition at line <b>1229</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
