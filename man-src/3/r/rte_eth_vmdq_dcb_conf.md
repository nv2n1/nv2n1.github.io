---
title: "rte_eth_vmdq_dcb_conf(3)"
name: "rte_eth_vmdq_dcb_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_vmdq_dcb_conf/"
description: "rte_eth_vmdq_dcb_conf"
---

<p>rte_eth_vmdq_dcb_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_eth_nb_pools nb_queue_pools uint8_t enable_default_pool uint8_t default_pool uint8_t nb_pool_maps struct { uint16_t vlan_id uint64_t pools } pool_map [RTE_ETH_VMDQ_MAX_VLAN_FILTERS] uint8_t dcb_tc [RTE_ETH_DCB_NUM_USER_PRIORITIES]</p><h2>Detailed Description</h2>
<p>A structure used to configure the VMDq+DCB feature of an Ethernet port.</p>

<p>Using this feature, packets are routed to a pool of queues, based on the VLAN ID in the VLAN tag, and then to a specific queue within that pool, using the user priority VLAN tag field.</p>

<p>A default pool may be used, if desired, to route all traffic which does not match the VLAN filter rules.</p>
<p>Definition at line <b>994</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_eth_nb_pools</b> nb_queue_pools</h3>
<p>With DCB, 16 or 32 pools</p>
<p>Definition at line <b>995</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t enable_default_pool</h3>
<p>If non-zero, use a default pool</p>
<p>Definition at line <b>996</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t default_pool</h3>
<p>The default pool, if applicable</p>
<p>Definition at line <b>997</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t nb_pool_maps</h3>
<p>We can have up to 64 filters/mappings</p>
<p>Definition at line <b>998</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t vlan_id</h3>
<p>The VLAN ID of the received frame</p>
<p>Definition at line <b>1000</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t pools</h3>
<p>Bitmask of pools for packet Rx</p>
<p>Definition at line <b>1001</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct { ... } pool_map[<b>RTE_ETH_VMDQ_MAX_VLAN_FILTERS</b>]</h3>
<p>VMDq VLAN pool maps.</p> <h3>uint8_t dcb_tc[<b>RTE_ETH_DCB_NUM_USER_PRIORITIES</b>]</h3>
<p>Selects a queue in a pool</p>
<p>Definition at line <b>1004</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
