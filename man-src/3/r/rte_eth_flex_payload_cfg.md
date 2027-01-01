---
title: "rte_eth_flex_payload_cfg(3)"
name: "rte_eth_flex_payload_cfg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_flex_payload_cfg/"
description: "rte_eth_flex_payload_cfg"
---

<p>rte_eth_flex_payload_cfg</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_eth_payload_type type uint16_t src_offset [RTE_ETH_FDIR_MAX_FLEXLEN]</p><h2>Detailed Description</h2>
<p>A structure used to select bytes extracted from the protocol layers to flexible payload for filter</p>
<p>Definition at line <b>386</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_eth_payload_type</b> type</h3>
<p>Payload type</p>
<p>Definition at line <b>387</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t src_offset[<b>RTE_ETH_FDIR_MAX_FLEXLEN</b>]</h3>
<p>Offset in bytes from the beginning of packet's payload src_offset[i] indicates the flexbyte i's offset in original packet payload. This value should be less than flex_payload_limit in struct <b>rte_eth_fdir_info</b>.</p>
<p>Definition at line <b>388</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
