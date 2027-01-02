---
title: "rte_port_fd_writer_nodrop_params(3)"
name: "rte_port_fd_writer_nodrop_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_fd_writer_nodrop_params/"
description: "rte_port_fd_writer_nodrop_params"
---

<p>rte_port_fd_writer_nodrop_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_fd.h&gt;</code></pre><h3>Data Fields</h3><p>int fd uint32_t n_retries</p><h2>Detailed Description</h2>
<p>fd_writer_nodrop port parameters</p>
<p>Definition at line <b>54</b> of file <b>rte_port_fd.h</b>.</p> <h2>Field Documentation</h2> <h3>int fd</h3>
<p>File descriptor Recommended write burst size. The actual burst size can be bigger or smaller than this value.</p>
<p>Definition at line <b>56</b> of file <b>rte_port_fd.h</b>.</p> <h3>uint32_t n_retries</h3>
<p>Maximum number of retries, 0 for no limit</p>
<p>Definition at line <b>64</b> of file <b>rte_port_fd.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
