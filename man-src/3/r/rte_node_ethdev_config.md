---
title: "rte_node_ethdev_config(3)"
name: "rte_node_ethdev_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_node_ethdev_config/"
description: "rte_node_ethdev_config"
---

<p>rte_node_ethdev_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_node_eth_api.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t port_id uint16_t num_rx_queues uint16_t num_tx_queues struct rte_mempool ** mp uint16_t mp_count</p><h2>Detailed Description</h2>
<p>Port config for ethdev_rx and ethdev_tx node.</p>
<p>Definition at line <b>31</b> of file <b>rte_node_eth_api.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t port_id</h3>
<p>Port identifier</p>
<p>Definition at line <b>32</b> of file <b>rte_node_eth_api.h</b>.</p> <h3>uint16_t num_rx_queues</h3>
<p>Number of Rx queues.</p>
<p>Definition at line <b>34</b> of file <b>rte_node_eth_api.h</b>.</p> <h3>uint16_t num_tx_queues</h3>
<p>Number of Tx queues.</p>
<p>Definition at line <b>36</b> of file <b>rte_node_eth_api.h</b>.</p> <h3>struct <b>rte_mempool</b>** mp</h3>
<p>Array of mempools associated to Rx queue.</p>
<p>Definition at line <b>38</b> of file <b>rte_node_eth_api.h</b>.</p> <h3>uint16_t mp_count</h3>
<p>Size of mp array.</p>
<p>Definition at line <b>40</b> of file <b>rte_node_eth_api.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
