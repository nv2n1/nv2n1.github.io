---
title: "rte_port_ring_writer_ras_params(3)"
name: "rte_port_ring_writer_ras_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_ring_writer_ras_params/"
description: "rte_port_ring_writer_ras_params"
---

<p>rte_port_ring_writer_ras_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_ras.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_ring * ring uint32_t tx_burst_sz</p><h2>Detailed Description</h2>
<p>ring_writer_ipv4_ras port parameters</p>
<p>Definition at line <b>35</b> of file <b>rte_port_ras.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_ring</b>* ring</h3>
<p>Underlying single consumer ring that has to be pre-initialized.</p>
<p>Definition at line <b>37</b> of file <b>rte_port_ras.h</b>.</p> <h3>uint32_t tx_burst_sz</h3>
<p>Recommended burst size to ring. The actual burst size can be bigger or smaller than this value.</p>
<p>Definition at line <b>41</b> of file <b>rte_port_ras.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
