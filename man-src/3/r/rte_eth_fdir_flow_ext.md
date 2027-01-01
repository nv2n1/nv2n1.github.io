---
title: "rte_eth_fdir_flow_ext(3)"
name: "rte_eth_fdir_flow_ext"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_fdir_flow_ext/"
description: "rte_eth_fdir_flow_ext"
---

<p>rte_eth_fdir_flow_ext</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t flexbytes [RTE_ETH_FDIR_MAX_FLEXLEN] uint8_t is_vf uint16_t dst_id</p><h2>Detailed Description</h2>
<p>A structure used to contain extend input of flow</p>
<p>Definition at line <b>285</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t flexbytes[<b>RTE_ETH_FDIR_MAX_FLEXLEN</b>]</h3>
<p>It is filled by the flexible payload to match.</p>
<p>Definition at line <b>287</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t is_vf</h3>
<p>1 for VF, 0 for port dev</p>
<p>Definition at line <b>289</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t dst_id</h3>
<p>VF ID, available when is_vf is 1</p>
<p>Definition at line <b>290</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
