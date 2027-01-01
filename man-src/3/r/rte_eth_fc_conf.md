---
title: "rte_eth_fc_conf(3)"
name: "rte_eth_fc_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_fc_conf/"
description: "rte_eth_fc_conf"
---

<p>rte_eth_fc_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t high_water uint32_t low_water uint16_t pause_time uint16_t send_xon enum rte_eth_fc_mode mode uint8_t mac_ctrl_frame_fwd uint8_t autoneg</p><h2>Detailed Description</h2>
<p>A structure used to configure Ethernet flow control parameter. These parameters will be configured into the register of the NIC. Please refer to the corresponding data sheet for proper value.</p>
<p>Definition at line <b>1408</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t high_water</h3>
<p>High threshold value to trigger XOFF</p>
<p>Definition at line <b>1409</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t low_water</h3>
<p>Low threshold value to trigger XON</p>
<p>Definition at line <b>1410</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t pause_time</h3>
<p>Pause quota in the Pause frame</p>
<p>Definition at line <b>1411</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t send_xon</h3>
<p>Is XON frame need be sent</p>
<p>Definition at line <b>1412</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_fc_mode</b> mode</h3>
<p>Link flow control mode</p>
<p>Definition at line <b>1413</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t mac_ctrl_frame_fwd</h3>
<p>Forward MAC control frames</p>
<p>Definition at line <b>1414</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t autoneg</h3>
<p>Use Pause autoneg</p>
<p>Definition at line <b>1415</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
