---
title: "rte_eth_conf(3)"
name: "rte_eth_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_conf/"
description: "rte_eth_conf"
---

<p>rte_eth_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t link_speeds struct rte_eth_rxmode rxmode struct rte_eth_txmode txmode uint32_t lpbk_mode struct { struct rte_eth_rss_conf rss_conf struct rte_eth_vmdq_dcb_conf vmdq_dcb_conf struct rte_eth_dcb_rx_conf dcb_rx_conf struct rte_eth_vmdq_rx_conf vmdq_rx_conf } rx_adv_conf union { struct rte_eth_vmdq_dcb_tx_conf vmdq_dcb_tx_conf struct rte_eth_dcb_tx_conf dcb_tx_conf struct rte_eth_vmdq_tx_conf vmdq_tx_conf } tx_adv_conf uint32_t dcb_capability_en struct rte_eth_intr_conf intr_conf</p><h2>Detailed Description</h2>
<p>A structure used to configure an Ethernet port. Depending upon the Rx multi-queue mode, extra advanced configuration settings may be needed.</p>
<p>Definition at line <b>1542</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t link_speeds</h3>
<p>bitmap of RTE_ETH_LINK_SPEED_XXX of speeds to be used. RTE_ETH_LINK_SPEED_FIXED disables link autonegotiation, and a unique speed shall be set. Otherwise, the bitmap defines the set of speeds to be advertised. If the special value RTE_ETH_LINK_SPEED_AUTONEG (0) is used, all speeds supported are advertised.</p>
<p>Definition at line <b>1543</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_rxmode</b> rxmode</h3>
<p>Port Rx configuration.</p>
<p>Definition at line <b>1550</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_txmode</b> txmode</h3>
<p>Port Tx configuration.</p>
<p>Definition at line <b>1551</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t lpbk_mode</h3>
<p>Loopback operation mode. By default the value is 0, meaning the loopback mode is disabled. Read the datasheet of given Ethernet controller for details. The possible values of this field are defined in implementation of each driver.</p>
<p>Definition at line <b>1552</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_rss_conf</b> rss_conf</h3>
<p>Port RSS configuration</p>
<p>Definition at line <b>1558</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_vmdq_dcb_conf</b> vmdq_dcb_conf</h3>
<p>Port VMDq+DCB configuration.</p>
<p>Definition at line <b>1560</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct rte_eth_dcb_rx_conf dcb_rx_conf</h3>
<p>Port DCB Rx configuration.</p>
<p>Definition at line <b>1562</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_vmdq_rx_conf</b> vmdq_rx_conf</h3>
<p>Port VMDq Rx configuration.</p>
<p>Definition at line <b>1564</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct { ... } rx_adv_conf</h3>
<p>Port Rx filtering configuration.</p> <h3>struct rte_eth_vmdq_dcb_tx_conf vmdq_dcb_tx_conf</h3>
<p>Port VMDq+DCB Tx configuration.</p>
<p>Definition at line <b>1568</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct rte_eth_dcb_tx_conf dcb_tx_conf</h3>
<p>Port DCB Tx configuration.</p>
<p>Definition at line <b>1570</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct rte_eth_vmdq_tx_conf vmdq_tx_conf</h3>
<p>Port VMDq Tx configuration.</p>
<p>Definition at line <b>1572</b> of file <b>rte_ethdev.h</b>.</p> <h3>union { ... } tx_adv_conf</h3>
<p>Port Tx DCB configuration (union).</p> <h3>uint32_t dcb_capability_en</h3>
<p>Currently,Priority Flow Control(PFC) are supported,if DCB with PFC is needed,and the variable must be set RTE_ETH_DCB_PFC_SUPPORT.</p>
<p>Definition at line <b>1576</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_eth_intr_conf</b> intr_conf</h3>
<p>Interrupt mode configuration.</p>
<p>Definition at line <b>1577</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
