---
title: "rte_eth_intr_conf(3)"
name: "rte_eth_intr_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_intr_conf/"
description: "rte_eth_intr_conf"
---

<p>rte_eth_intr_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t lsc:1 uint32_t rxq:1 uint32_t rmv:1</p><h2>Detailed Description</h2>
<p>A structure used to enable/disable specific device interrupts.</p>
<p>Definition at line <b>1526</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t lsc</h3>
<p>enable/disable lsc interrupt. 0 (default) - disable, 1 enable</p>
<p>Definition at line <b>1528</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t rxq</h3>
<p>enable/disable rxq interrupt. 0 (default) - disable, 1 enable</p>
<p>Definition at line <b>1530</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t rmv</h3>
<p>enable/disable rmv interrupt. 0 (default) - disable, 1 enable</p>
<p>Definition at line <b>1532</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
