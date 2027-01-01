---
title: "rte_eth_txmode(3)"
name: "rte_eth_txmode"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_txmode/"
description: "rte_eth_txmode"
---

<p>rte_eth_txmode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_eth_tx_mq_mode mq_mode uint64_t offloads __extension__ uint8_t hw_vlan_reject_tagged: 1 __extension__ uint8_t hw_vlan_reject_untagged: 1 __extension__ uint8_t hw_vlan_insert_pvid: 1 uint64_t reserved_64s [2] void * reserved_ptrs [2]</p><h2>Detailed Description</h2>
<p>A structure used to configure the Tx features of an Ethernet port.</p>
<p>Definition at line <b>1041</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_eth_tx_mq_mode</b> mq_mode</h3>
<p>Tx multi-queues mode.</p>
<p>Definition at line <b>1042</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t offloads</h3>
<p>Per-port Tx offloads to be set using RTE_ETH_TX_OFFLOAD_* flags. Only offloads set on tx_offload_capa field on <b>rte_eth_dev_info</b> structure are allowed to be set.</p>
<p>Definition at line <b>1048</b> of file <b>rte_ethdev.h</b>.</p> <h3>__extension__ uint8_t hw_vlan_reject_tagged</h3>
<p>If set, reject sending out tagged pkts</p>
<p>Definition at line <b>1053</b> of file <b>rte_ethdev.h</b>.</p> <h3>__extension__ uint8_t hw_vlan_reject_untagged</h3>
<p>If set, reject sending out untagged pkts</p>
<p>Definition at line <b>1055</b> of file <b>rte_ethdev.h</b>.</p> <h3>__extension__ uint8_t hw_vlan_insert_pvid</h3>
<p>If set, enable port based VLAN insertion</p>
<p>Definition at line <b>1057</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t reserved_64s[2]</h3>
<p>Reserved for future fields</p>
<p>Definition at line <b>1059</b> of file <b>rte_ethdev.h</b>.</p> <h3>void* reserved_ptrs[2]</h3>
<p>Reserved for future fields</p>
<p>Definition at line <b>1060</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
