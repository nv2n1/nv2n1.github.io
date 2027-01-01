---
title: "rte_eth_rxseg_capa(3)"
name: "rte_eth_rxseg_capa"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_rxseg_capa/"
description: "rte_eth_rxseg_capa"
---

<p>rte_eth_rxseg_capa</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>__extension__ uint32_t multi_pools:1 uint32_t offset_allowed:1 uint32_t offset_align_log2:4 uint16_t max_nseg uint16_t reserved</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice.</p>
<p>Ethernet device Rx buffer segmentation capabilities.</p>
<p>Definition at line <b>1756</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>__extension__ uint32_t multi_pools</h3>
<p>Supports receiving to multiple pools.</p>
<p>Definition at line <b>1758</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t offset_allowed</h3>
<p>Supports buffer offsets.</p>
<p>Definition at line <b>1759</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t offset_align_log2</h3>
<p>Required offset alignment.</p>
<p>Definition at line <b>1760</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t max_nseg</h3>
<p>Maximum amount of segments to split.</p>
<p>Definition at line <b>1761</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t reserved</h3>
<p>Reserved field.</p>
<p>Definition at line <b>1762</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
