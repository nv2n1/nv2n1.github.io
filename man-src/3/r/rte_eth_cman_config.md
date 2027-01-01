---
title: "rte_eth_cman_config(3)"
name: "rte_eth_cman_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_cman_config/"
description: "rte_eth_cman_config"
---

<p>rte_eth_cman_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_eth_cman_obj obj enum rte_cman_mode mode</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change, or be removed, without prior notice</p>
<p>A structure used to configure the ethdev congestion management.</p>
<p>Definition at line <b>6103</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_eth_cman_obj</b> obj</h3>
<p>Congestion management object</p>
<p>Definition at line <b>6105</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_cman_mode</b> mode</h3>
<p>Congestion management mode</p>
<p>Definition at line <b>6107</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t rx_queue</h3>
<p>Rx queue to configure congestion management.</p>

<p>Valid when object is RTE_ETH_CMAN_OBJ_RX_QUEUE or RTE_ETH_CMAN_OBJ_RX_QUEUE_MEMPOOL.</p>
<p>Definition at line <b>6115</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t rsvd_obj_params[4]</h3>
<p>Reserved for future fields. It must be set to 0 when <b>rte_eth_cman_config_set()</b> is invoked and will be returned as 0 when <b>rte_eth_cman_config_get()</b> is invoked.</p>
<p>Definition at line <b>6122</b> of file <b>rte_ethdev.h</b>.</p> <h3>struct <b>rte_cman_red_params</b> red</h3>
<p>RED configuration parameters.</p>

<p>Valid when mode is RTE_CMAN_RED.</p>
<p>Definition at line <b>6130</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t rsvd_mode_params[4]</h3>
<p>Reserved for future fields. It must be set to 0 when <b>rte_eth_cman_config_set()</b> is invoked and will be returned as 0 when <b>rte_eth_cman_config_get()</b> is invoked.</p>
<p>Definition at line <b>6137</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
