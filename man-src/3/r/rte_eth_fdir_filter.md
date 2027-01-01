---
title: "rte_eth_fdir_filter(3)"
name: "rte_eth_fdir_filter"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_fdir_filter/"
description: "rte_eth_fdir_filter"
---

<p>rte_eth_fdir_filter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t soft_id struct rte_eth_fdir_input input struct rte_eth_fdir_action action</p><h2>Detailed Description</h2>
<p>A structure used to define the flow director filter entry.</p>
<p>Definition at line <b>340</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t soft_id</h3>
<p>ID, an unique value is required when deal with FDIR entry</p>
<p>Definition at line <b>341</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>struct <b>rte_eth_fdir_input</b> input</h3>
<p>Input set</p>
<p>Definition at line <b>343</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>struct <b>rte_eth_fdir_action</b> action</h3>
<p>Action taken when match</p>
<p>Definition at line <b>344</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
