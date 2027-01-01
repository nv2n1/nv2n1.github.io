---
title: "rte_eth_fdir_masks(3)"
name: "rte_eth_fdir_masks"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_fdir_masks/"
description: "rte_eth_fdir_masks"
---

<p>rte_eth_fdir_masks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t vlan_tci_mask struct rte_eth_ipv4_flow ipv4_mask struct rte_eth_ipv6_flow ipv6_mask uint16_t src_port_mask uint16_t dst_port_mask uint8_t mac_addr_byte_mask uint32_t tunnel_id_mask uint8_t tunnel_type_mask</p><h2>Detailed Description</h2>
<p>A structure used to configure FDIR masks that are used by the device to match the various fields of Rx packet headers.</p>
<p>Definition at line <b>351</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t vlan_tci_mask</h3>
<p>Bit mask for vlan_tci in big endian</p>
<p>Definition at line <b>352</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>struct <b>rte_eth_ipv4_flow</b> ipv4_mask</h3>
<p>Bit mask for ipv4 flow in big endian.</p>
<p>Definition at line <b>354</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>struct <b>rte_eth_ipv6_flow</b> ipv6_mask</h3>
<p>Bit mask for ipv6 flow in big endian.</p>
<p>Definition at line <b>356</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t src_port_mask</h3>
<p>Bit mask for L4 source port in big endian.</p>
<p>Definition at line <b>358</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t dst_port_mask</h3>
<p>Bit mask for L4 destination port in big endian.</p>
<p>Definition at line <b>360</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t mac_addr_byte_mask</h3>
<p>6 bit mask for proper 6 bytes of Mac address, bit 0 matches the first byte on the wire</p>
<p>Definition at line <b>363</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t tunnel_id_mask</h3>
<p>Bit mask for tunnel ID in big endian.</p>
<p>Definition at line <b>365</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t tunnel_type_mask</h3>
<p>1 - Match tunnel type, 0 - Ignore tunnel type.</p>
<p>Definition at line <b>366</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
