---
title: "rte_eth_vmdq_rx_conf(3)"
name: "rte_eth_vmdq_rx_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_vmdq_rx_conf/"
description: "rte_eth_vmdq_rx_conf"
---

<p>rte_eth_vmdq_rx_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_eth_nb_pools nb_queue_pools uint8_t enable_default_pool uint8_t default_pool uint8_t enable_loop_back uint8_t nb_pool_maps uint32_t rx_mode struct { uint16_t vlan_id uint64_t pools } pool_map [RTE_ETH_VMDQ_MAX_VLAN_FILTERS]</p><h2>Detailed Description</h2>
<p>A structure used to configure the VMDq feature of an Ethernet port when not combined with the DCB feature.</p>

<p>Using this feature, packets are routed to a pool of queues. By default, the pool selection is based on the MAC address, the VLAN ID in the VLAN tag as specified in the pool_map array. Passing the RTE_ETH_VMDQ_ACCEPT_UNTAG in the rx_mode field allows pool selection using only the MAC address. MAC address to pool mapping is done using the rte_eth_dev_mac_addr_add function, with the pool parameter corresponding to the pool ID.</p>

<p>Queue selection within the selected pool will be done using RSS when it is enabled or revert to the first queue of the pool if not.</p>

<p>A default pool may be used, if desired, to route all traffic which does not match the VLAN filter rules or any pool MAC address.</p>
<p>Definition at line <b>1025</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_eth_nb_pools</b> nb_queue_pools</h3>
<p>VMDq only mode, 8 or 64 pools</p>
<p>Definition at line <b>1026</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t enable_default_pool</h3>
<p>If non-zero, use a default pool</p>
<p>Definition at line <b>1027</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t default_pool</h3>
<p>The default pool, if applicable</p>
<p>Definition at line <b>1028</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t enable_loop_back</h3>
<p>Enable VT loop back</p>
<p>Definition at line <b>1029</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t nb_pool_maps</h3>
<p>We can have up to 64 filters/mappings</p>
<p>Definition at line <b>1030</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t rx_mode</h3>
<p>Flags from RTE_ETH_VMDQ_ACCEPT_*</p>
<p>Definition at line <b>1031</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t vlan_id</h3>
<p>The VLAN ID of the received frame</p>
<p>Definition at line <b>1033</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t pools</h3>
<p>Bitmask of pools for packet Rx</p>
<p>Definition at line <b>1034</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct { ... } pool_map[<b>RTE_ETH_VMDQ_MAX_VLAN_FILTERS</b>]</h3>
<p>VMDq VLAN pool maps.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
