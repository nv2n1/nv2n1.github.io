---
title: "rte_eth_fdir_input(3)"
name: "rte_eth_fdir_input"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_fdir_input/"
description: "rte_eth_fdir_input"
---

<p>rte_eth_fdir_input</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>union rte_eth_fdir_flow flow struct rte_eth_fdir_flow_ext flow_ext</p><h2>Detailed Description</h2>
<p>A structure used to define the input for a flow director filter entry</p>
<p>Definition at line <b>296</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>union <b>rte_eth_fdir_flow</b> flow</h3>
<p>Flow fields to match, dependent on flow_type</p>
<p>Definition at line <b>298</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>struct <b>rte_eth_fdir_flow_ext</b> flow_ext</h3>
<p>Additional fields to match</p>
<p>Definition at line <b>300</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
