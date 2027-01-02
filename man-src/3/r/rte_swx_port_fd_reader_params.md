---
title: "rte_swx_port_fd_reader_params(3)"
name: "rte_swx_port_fd_reader_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_port_fd_reader_params/"
description: "rte_swx_port_fd_reader_params"
---

<p>rte_swx_port_fd_reader_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_port_fd.h&gt;</code></pre><h3>Data Fields</h3><p>int fd uint32_t mtu struct rte_mempool * mempool uint32_t burst_size</p><h2>Detailed Description</h2>
<p>fd_reader port parameters</p>
<p>Definition at line <b>22</b> of file <b>rte_swx_port_fd.h</b>.</p> <h2>Field Documentation</h2> <h3>int fd</h3>
<p>File descriptor. Must be valid and opened in non-blocking mode.</p>
<p>Definition at line <b>24</b> of file <b>rte_swx_port_fd.h</b>.</p> <h3>uint32_t mtu</h3>
<p>Maximum Transfer Unit (MTU)</p>
<p>Definition at line <b>27</b> of file <b>rte_swx_port_fd.h</b>.</p> <h3>struct <b>rte_mempool</b>* mempool</h3>
<p>Pre-initialized buffer pool</p>
<p>Definition at line <b>30</b> of file <b>rte_swx_port_fd.h</b>.</p> <h3>uint32_t burst_size</h3>
<p>RX burst size</p>
<p>Definition at line <b>33</b> of file <b>rte_swx_port_fd.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
