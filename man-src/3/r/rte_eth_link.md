---
title: "rte_eth_link(3)"
name: "rte_eth_link"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_link/"
description: "rte_eth_link"
---

<p>rte_eth_link</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h2>Detailed Description</h2>
<p>A structure used to retrieve link-level information of an Ethernet port.</p>
<p>Definition at line <b>362</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t val64</h3>
<p>used for atomic64 read/write</p>
<p>Definition at line <b>364</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t link_speed</h3>
<p>RTE_ETH_SPEED_NUM_</p>
<p>Definition at line <b>367</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t link_duplex</h3>
<p>RTE_ETH_LINK_[HALF/FULL]_DUPLEX</p>
<p>Definition at line <b>368</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t link_autoneg</h3>
<p>RTE_ETH_LINK_[AUTONEG/FIXED]</p>
<p>Definition at line <b>369</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t link_status</h3>
<p>RTE_ETH_LINK_[DOWN/UP]</p>
<p>Definition at line <b>370</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t link_connector</h3>
<p>RTE_ETH_LINK_CONNECTOR_XXX</p>
<p>Definition at line <b>371</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
