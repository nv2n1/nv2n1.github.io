---
title: "rte_eth_dev_info(3)"
name: "rte_eth_dev_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_dev_info/"
description: "rte_eth_dev_info"
---

<p>rte_eth_dev_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_device * device const char * driver_name unsigned int if_index uint16_t min_mtu uint16_t max_mtu const uint32_t * dev_flags uint32_t min_rx_bufsize uint32_t max_rx_bufsize uint32_t max_rx_pktlen uint32_t max_lro_pkt_size uint16_t max_rx_queues uint16_t max_tx_queues uint32_t max_mac_addrs uint32_t max_hash_mac_addrs uint16_t max_vfs uint16_t max_vmdq_pools struct rte_eth_rxseg_capa rx_seg_capa uint64_t rx_offload_capa uint64_t tx_offload_capa uint64_t rx_queue_offload_capa uint64_t tx_queue_offload_capa uint16_t reta_size uint8_t hash_key_size uint64_t flow_type_rss_offloads struct rte_eth_rxconf default_rxconf struct rte_eth_txconf default_txconf uint16_t vmdq_queue_base uint16_t vmdq_queue_num uint16_t vmdq_pool_base struct rte_eth_desc_lim rx_desc_lim struct rte_eth_desc_lim tx_desc_lim uint32_t speed_capa uint16_t nb_rx_queues uint16_t nb_tx_queues uint16_t max_rx_mempools struct rte_eth_dev_portconf default_rxportconf struct rte_eth_dev_portconf default_txportconf uint64_t dev_capa struct rte_eth_switch_info switch_info enum rte_eth_err_handle_mode err_handle_mode uint64_t reserved_64s [2] void * reserved_ptrs [2]</p><h2>Detailed Description</h2>
<p>A structure used to retrieve the contextual information of an Ethernet device, such as the controlling driver of the device, etc...</p>
<p>Definition at line <b>1806</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_device* device</h3>
<p>Generic device information</p>
<p>Definition at line <b>1807</b> of file <b>rte_ethdev.h</b>.</p> <h3>const char* driver_name</h3>
<p>Device Driver name.</p>
<p>Definition at line <b>1808</b> of file <b>rte_ethdev.h</b>.</p> <h3>unsigned int if_index</h3>
<p>Index to bound host interface, or 0 if none. Use if_indextoname() to translate into an interface name.</p>
<p>Definition at line <b>1809</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t min_mtu</h3>
<p>Minimum MTU allowed</p>
<p>Definition at line <b>1811</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t max_mtu</h3>
<p>Maximum MTU allowed</p>
<p>Definition at line <b>1812</b> of file <b>rte_ethdev.h</b>.</p> <h3>const uint32_t* dev_flags</h3>
<p>Device flags</p>
<p>Definition at line <b>1813</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t min_rx_bufsize</h3>
<p>Minimum Rx buffer size per descriptor supported by HW.</p>
<p>Definition at line <b>1815</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t max_rx_bufsize</h3>
<p>Maximum Rx buffer size per descriptor supported by HW. The value is not enforced, information only to application to optimize mbuf size. Its value is UINT32_MAX when not specified by the driver.</p>
<p>Definition at line <b>1822</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t max_rx_pktlen</h3>
<p>Maximum configurable length of Rx pkt.</p>
<p>Definition at line <b>1823</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t max_lro_pkt_size</h3>
<p>Maximum configurable size of LRO aggregated packet.</p>
<p>Definition at line <b>1825</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t max_rx_queues</h3>
<p>Maximum number of Rx queues.</p>
<p>Definition at line <b>1826</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t max_tx_queues</h3>
<p>Maximum number of Tx queues.</p>
<p>Definition at line <b>1827</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t max_mac_addrs</h3>
<p>Maximum number of MAC addresses.</p>
<p>Definition at line <b>1828</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t max_hash_mac_addrs</h3>
<p>Maximum number of hash MAC addresses for MTA and UTA.</p>
<p>Definition at line <b>1830</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t max_vfs</h3>
<p>Maximum number of VFs.</p>
<p>Definition at line <b>1831</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t max_vmdq_pools</h3>
<p>Maximum number of VMDq pools.</p>
<p>Definition at line <b>1832</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_rxseg_capa</b> rx_seg_capa</h3>
<p>Segmentation capability.</p>
<p>Definition at line <b>1833</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t rx_offload_capa</h3>
<p>All Rx offload capabilities including all per-queue ones</p>
<p>Definition at line <b>1835</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t tx_offload_capa</h3>
<p>All Tx offload capabilities including all per-queue ones</p>
<p>Definition at line <b>1837</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t rx_queue_offload_capa</h3>
<p>Device per-queue Rx offload capabilities.</p>
<p>Definition at line <b>1839</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t tx_queue_offload_capa</h3>
<p>Device per-queue Tx offload capabilities.</p>
<p>Definition at line <b>1841</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t reta_size</h3>
<p>Device redirection table size, the total number of entries.</p>
<p>Definition at line <b>1843</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t hash_key_size</h3>
<p>Hash key size in bytes</p>
<p>Definition at line <b>1844</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t flow_type_rss_offloads</h3>
<p>RSS hash algorithms capabilities Bit mask of RSS offloads, the bit offset also means flow type</p>
<p>Definition at line <b>1847</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_rxconf</b> default_rxconf</h3>
<p>Default Rx configuration</p>
<p>Definition at line <b>1848</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_txconf</b> default_txconf</h3>
<p>Default Tx configuration</p>
<p>Definition at line <b>1849</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t vmdq_queue_base</h3>
<p>First queue ID for VMDq pools.</p>
<p>Definition at line <b>1850</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t vmdq_queue_num</h3>
<p>Queue number for VMDq pools.</p>
<p>Definition at line <b>1851</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t vmdq_pool_base</h3>
<p>First ID of VMDq pools.</p>
<p>Definition at line <b>1852</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_desc_lim</b> rx_desc_lim</h3>
<p>Rx descriptors limits</p>
<p>Definition at line <b>1853</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_desc_lim</b> tx_desc_lim</h3>
<p>Tx descriptors limits</p>
<p>Definition at line <b>1854</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t speed_capa</h3>
<p>Supported speeds bitmap (RTE_ETH_LINK_SPEED_).</p>
<p>Definition at line <b>1855</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t nb_rx_queues</h3>
<p>Configured number of Rx/Tx queues Number of Rx queues.</p>
<p>Definition at line <b>1857</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t nb_tx_queues</h3>
<p>Number of Tx queues.</p>
<p>Definition at line <b>1858</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t max_rx_mempools</h3>
<p>Maximum number of Rx mempools supported per Rx queue.</p>

<p>Value greater than 0 means that the driver supports Rx queue mempools specification via rx_conf-&gt;rx_mempools.</p>
<p>Definition at line <b>1865</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_dev_portconf</b> default_rxportconf</h3>
<p>Rx parameter recommendations</p>
<p>Definition at line <b>1867</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_dev_portconf</b> default_txportconf</h3>
<p>Tx parameter recommendations</p>
<p>Definition at line <b>1869</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t dev_capa</h3>
<p>Generic device capabilities (RTE_ETH_DEV_CAPA_).</p>
<p>Definition at line <b>1871</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_switch_info</b> switch_info</h3>
<p>Switching information for ports on a device with a embedded managed interconnect/switch.</p>
<p>Definition at line <b>1876</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_err_handle_mode</b> err_handle_mode</h3>
<p>Supported error handling mode.</p>
<p>Definition at line <b>1878</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t reserved_64s[2]</h3>
<p>Reserved for future fields</p>
<p>Definition at line <b>1880</b> of file <b>rte_ethdev.h</b>.</p> <h3>void* reserved_ptrs[2]</h3>
<p>Reserved for future fields</p>
<p>Definition at line <b>1881</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
