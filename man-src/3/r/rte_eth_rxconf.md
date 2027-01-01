---
title: "rte_eth_rxconf(3)"
name: "rte_eth_rxconf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_rxconf/"
description: "rte_eth_rxconf"
---

<p>rte_eth_rxconf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_eth_thresh rx_thresh uint16_t rx_free_thresh uint8_t rx_drop_en uint8_t rx_deferred_start uint16_t rx_nseg uint16_t share_group uint16_t share_qid uint64_t offloads union rte_eth_rxseg * rx_seg struct rte_mempool ** rx_mempools uint64_t reserved_64s [2] void * reserved_ptrs [2]</p><h2>Detailed Description</h2>
<p>A structure used to configure an Rx ring of an Ethernet port.</p>
<p>Definition at line <b>1156</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_eth_thresh</b> rx_thresh</h3>
<p>Rx ring threshold registers.</p>
<p>Definition at line <b>1157</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t rx_free_thresh</h3>
<p>Drives the freeing of Rx descriptors.</p>
<p>Definition at line <b>1158</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t rx_drop_en</h3>
<p>Drop packets if no descriptors are available.</p>
<p>Definition at line <b>1159</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t rx_deferred_start</h3>
<p>Do not start queue with <b>rte_eth_dev_start()</b>.</p>
<p>Definition at line <b>1160</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t rx_nseg</h3>
<p>Number of descriptions in rx_seg array.</p>
<p>Definition at line <b>1161</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t share_group</h3>
<p>Share group index in Rx domain and switch domain. Non-zero value to enable Rx queue share, zero value disable share. PMD is responsible for Rx queue consistency checks to avoid member port's configuration contradict to each other.</p>
<p>Definition at line <b>1168</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t share_qid</h3>
<p>Shared Rx queue ID in group</p>
<p>Definition at line <b>1169</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t offloads</h3>
<p>Per-queue Rx offloads to be set using RTE_ETH_RX_OFFLOAD_* flags. Only offloads set on rx_queue_offload_capa or rx_offload_capa fields on <b>rte_eth_dev_info</b> structure are allowed to be set.</p>
<p>Definition at line <b>1175</b> of file <b>rte_ethdev.h</b>.</p> <h3>union <b>rte_eth_rxseg</b>* rx_seg</h3>
<p>Points to the array of segment descriptions for an entire packet. Array elements are properties for consecutive Rx segments.</p>

<p>The supported capabilities of receiving segmentation is reported in <b>rte_eth_dev_info.rx_seg_capa</b> field.</p>
<p>Definition at line <b>1183</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_mempool</b>** rx_mempools</h3>
<p>Array of mempools to allocate Rx buffers from.</p>

<p>This provides support for multiple mbuf pools per Rx queue. The capability is reported in device info via positive max_rx_mempools.</p>

<p>It could be useful for more efficient usage of memory when an application creates different mempools to steer the specific size of the packet.</p>

<p>If many mempools are specified, packets received using Rx burst may belong to any provided mempool. From ethdev user point of view it is undefined how PMD/NIC chooses mempool for a packet.</p>

<p>If Rx scatter is enabled, a packet may be delivered using a chain of mbufs obtained from single mempool or multiple mempools based on the NIC implementation.</p>
<p>Definition at line <b>1204</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t reserved_64s[2]</h3>
<p>&lt; Number of Rx mempools Reserved for future fields</p>
<p>Definition at line <b>1207</b> of file <b>rte_ethdev.h</b>.</p> <h3>void* reserved_ptrs[2]</h3>
<p>Reserved for future fields</p>
<p>Definition at line <b>1208</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
