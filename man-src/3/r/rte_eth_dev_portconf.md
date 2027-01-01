---
title: "rte_eth_dev_portconf(3)"
name: "rte_eth_dev_portconf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_dev_portconf/"
description: "rte_eth_dev_portconf"
---

<p>rte_eth_dev_portconf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t burst_size uint16_t ring_size uint16_t nb_queues</p><h2>Detailed Description</h2>
<p>Preferred Rx/Tx port parameters. There are separate instances of this structure for transmission and reception respectively.</p>
<p>Definition at line <b>1716</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t burst_size</h3>
<p>Device-preferred burst size</p>
<p>Definition at line <b>1717</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t ring_size</h3>
<p>Device-preferred size of queue rings</p>
<p>Definition at line <b>1718</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t nb_queues</h3>
<p>Device-preferred number of queues</p>
<p>Definition at line <b>1719</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
