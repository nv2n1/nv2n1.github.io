---
title: "rte_gpu_comm_pkt(3)"
name: "rte_gpu_comm_pkt"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gpu_comm_pkt/"
description: "rte_gpu_comm_pkt"
---

<p>rte_gpu_comm_pkt</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_gpudev.h&gt;</code></pre><h3>Data Fields</h3><p>uintptr_t addr size_t size</p><h2>Detailed Description</h2>
<p>List of packets shared among CPU and device.</p>
<p>Definition at line <b>97</b> of file <b>rte_gpudev.h</b>.</p> <h2>Field Documentation</h2> <h3>uintptr_t addr</h3>
<p>Address of the packet in memory (e.g. mbuf-&gt;buf_addr).</p>
<p>Definition at line <b>99</b> of file <b>rte_gpudev.h</b>.</p> <h3>size_t size</h3>
<p>Size in byte of the packet.</p>
<p>Definition at line <b>101</b> of file <b>rte_gpudev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
