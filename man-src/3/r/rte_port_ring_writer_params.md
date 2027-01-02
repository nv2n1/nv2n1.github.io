---
title: "rte_port_ring_writer_params(3)"
name: "rte_port_ring_writer_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_ring_writer_params/"
description: "rte_port_ring_writer_params"
---

<p>rte_port_ring_writer_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_ring.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_ring * ring uint32_t tx_burst_sz</p><h2>Detailed Description</h2>
<p>ring_writer port parameters</p>
<p>Definition at line <b>40</b> of file <b>rte_port_ring.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_ring</b>* ring</h3>
<p>Underlying producer ring that has to be pre-initialized</p>
<p>Definition at line <b>42</b> of file <b>rte_port_ring.h</b>.</p> <h3>uint32_t tx_burst_sz</h3>
<p>Recommended burst size to ring. The actual burst size can be bigger or smaller than this value.</p>
<p>Definition at line <b>46</b> of file <b>rte_port_ring.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
