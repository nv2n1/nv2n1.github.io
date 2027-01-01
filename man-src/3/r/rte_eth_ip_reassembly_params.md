---
title: "rte_eth_ip_reassembly_params(3)"
name: "rte_eth_ip_reassembly_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_ip_reassembly_params/"
description: "rte_eth_ip_reassembly_params"
---

<p>rte_eth_ip_reassembly_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t timeout_ms uint16_t max_frags uint16_t flags</p><h2>Detailed Description</h2>
<p>A structure used to get/set IP reassembly configuration. It is also used to get the maximum capability values that a PMD can support.</p>

<p>If <b>rte_eth_ip_reassembly_capability_get()</b> returns 0, IP reassembly can be enabled using <b>rte_eth_ip_reassembly_conf_set()</b> and params values lower than capability params can be set in the PMD.</p>
<p>Definition at line <b>5871</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t timeout_ms</h3>
<p>Maximum time in ms which PMD can wait for other fragments.</p>
<p>Definition at line <b>5873</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t max_frags</h3>
<p>Maximum number of fragments that can be reassembled.</p>
<p>Definition at line <b>5875</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t flags</h3>
<p>Flags to enable reassembly of packet types - RTE_ETH_DEV_REASSEMBLY_F_xxx.</p>
<p>Definition at line <b>5880</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
