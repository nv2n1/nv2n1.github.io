---
title: "rte_eth_rxmode(3)"
name: "rte_eth_rxmode"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_rxmode/"
description: "rte_eth_rxmode"
---

<p>rte_eth_rxmode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_eth_rx_mq_mode mq_mode uint32_t mtu uint32_t max_lro_pkt_size uint64_t offloads uint64_t reserved_64s [2] void * reserved_ptrs [2]</p><h2>Detailed Description</h2>
<p>A structure used to configure the Rx features of an Ethernet port.</p>
<p>Definition at line <b>455</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_eth_rx_mq_mode</b> mq_mode</h3>
<p>The multi-queue packet distribution mode to be used, e.g. RSS.</p>
<p>Definition at line <b>457</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t mtu</h3>
<p>Requested MTU.</p>
<p>Definition at line <b>458</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t max_lro_pkt_size</h3>
<p>Maximum allowed size of LRO aggregated packet.</p>
<p>Definition at line <b>460</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t offloads</h3>
<p>Per-port Rx offloads to be set using RTE_ETH_RX_OFFLOAD_* flags. Only offloads set on rx_offload_capa field on <b>rte_eth_dev_info</b> structure are allowed to be set.</p>
<p>Definition at line <b>466</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t reserved_64s[2]</h3>
<p>Reserved for future fields</p>
<p>Definition at line <b>468</b> of file <b>rte_ethdev.h</b>.</p> <h3>void* reserved_ptrs[2]</h3>
<p>Reserved for future fields</p>
<p>Definition at line <b>469</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
