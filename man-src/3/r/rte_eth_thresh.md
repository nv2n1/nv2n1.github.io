---
title: "rte_eth_thresh(3)"
name: "rte_eth_thresh"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_thresh/"
description: "rte_eth_thresh"
---

<p>rte_eth_thresh</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t pthresh uint8_t hthresh uint8_t wthresh</p><h2>Detailed Description</h2>
<p>A structure used to configure the ring threshold registers of an Rx/Tx queue for an Ethernet port.</p>
<p>Definition at line <b>401</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t pthresh</h3>
<p>Ring prefetch threshold.</p>
<p>Definition at line <b>402</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t hthresh</h3>
<p>Ring host threshold.</p>
<p>Definition at line <b>403</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t wthresh</h3>
<p>Ring writeback threshold.</p>
<p>Definition at line <b>404</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
