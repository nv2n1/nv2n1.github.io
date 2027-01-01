---
title: "rte_eth_desc_lim(3)"
name: "rte_eth_desc_lim"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_desc_lim/"
description: "rte_eth_desc_lim"
---

<p>rte_eth_desc_lim</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t nb_max uint16_t nb_min uint16_t nb_align uint16_t nb_seg_max uint16_t nb_mtu_seg_max</p><h2>Detailed Description</h2>
<p>A structure contains information about HW descriptor ring limitations.</p>
<p>Definition at line <b>1364</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t nb_max</h3>
<p>Max allowed number of descriptors.</p>
<p>Definition at line <b>1365</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t nb_min</h3>
<p>Min allowed number of descriptors.</p>
<p>Definition at line <b>1366</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t nb_align</h3>
<p>Number of descriptors should be aligned to.</p>
<p>Definition at line <b>1367</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t nb_seg_max</h3>
<p>Max allowed number of segments per whole packet.</p>

<dl> 
<dt>•</dt> 
<dd>For TSO packet this is the total number of data descriptors allowed by device.</dd>
</dl>
<p><b>See also</b></p>
<p><b>nb_mtu_seg_max</b></p>
<p>Definition at line <b>1377</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t nb_mtu_seg_max</h3>
<p>Max number of segments per one MTU.</p>

<ul> <li>For non-TSO packet, this is the maximum allowed number of segments in a single transmit packet.</li> <li>For TSO packet each segment within the TSO may span up to this value.</li>
</ul>
<p><b>See also</b></p>
<p><b>nb_seg_max</b></p>
<p>Definition at line <b>1390</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
