---
title: "rte_port_fd_writer_nodrop_ops(3)"
name: "rte_port_fd_writer_nodrop_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_fd_writer_nodrop_ops/"
description: "rte_port_fd.h"
---

<p>rte_port_fd.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include 'rte_port.h'</code></pre><h3>Data Structures</h3><p>struct rte_port_fd_reader_params struct rte_port_fd_writer_params struct rte_port_fd_writer_nodrop_params</p><h3>Variables</h3><p>struct rte_port_in_ops rte_port_fd_reader_ops struct rte_port_out_ops rte_port_fd_writer_ops struct rte_port_out_ops rte_port_fd_writer_nodrop_ops</p><h2>Detailed Description</h2>
<p>RTE Port FD Device</p>

<p>fd_reader: input port built on top of valid non-blocking file descriptor fd_writer: output port built on top of valid non-blocking file descriptor</p>
<p>Definition in file <b>rte_port_fd.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct <b>rte_port_in_ops</b> rte_port_fd_reader_ops [extern]</h3>
<p>fd_reader port operations</p> <h3>struct <b>rte_port_out_ops</b> rte_port_fd_writer_ops [extern]</h3>
<p>fd_writer port operations</p> <h3>struct <b>rte_port_out_ops</b> rte_port_fd_writer_nodrop_ops [extern]</h3>
<p>fd_writer_nodrop port operations</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
