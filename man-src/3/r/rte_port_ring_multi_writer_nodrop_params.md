---
title: "rte_port_ring_multi_writer_nodrop_params(3)"
name: "rte_port_ring_multi_writer_nodrop_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_ring_multi_writer_nodrop_params/"
description: "rte_port_ring.h"
---

<p>rte_port_ring.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include 'rte_port.h'</code></pre><h3>Data Structures</h3><p>struct rte_port_ring_reader_params struct rte_port_ring_writer_params struct rte_port_ring_writer_nodrop_params</p><h3>Macros</h3><pre><code>#define rte_port_ring_multi_reader_params rte_port_ring_reader_params
#define rte_port_ring_multi_writer_params rte_port_ring_writer_params
#define rte_port_ring_multi_writer_nodrop_params rte_port_ring_writer_nodrop_params</code></pre><h3>Variables</h3><p>struct rte_port_in_ops rte_port_ring_reader_ops struct rte_port_out_ops rte_port_ring_writer_ops struct rte_port_out_ops rte_port_ring_writer_nodrop_ops struct rte_port_in_ops rte_port_ring_multi_reader_ops struct rte_port_out_ops rte_port_ring_multi_writer_ops struct rte_port_out_ops rte_port_ring_multi_writer_nodrop_ops</p><h2>Detailed Description</h2>
<p>RTE Port Ring</p>

<p>ring_reader: input port built on top of pre-initialized single consumer ring ring_writer: output port built on top of pre-initialized single producer ring ring_multi_reader: input port built on top of pre-initialized multi consumers ring ring_multi_writer: output port built on top of pre-initialized multi producers ring</p>
<p>Definition in file <b>rte_port_ring.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define rte_port_ring_multi_reader_params <b>rte_port_ring_reader_params</b></h3>
<p>ring_multi_reader port parameters</p>
<p>Definition at line <b>69</b> of file <b>rte_port_ring.h</b>.</p> <h3>#define rte_port_ring_multi_writer_params <b>rte_port_ring_writer_params</b></h3>
<p>ring_multi_writer port parameters</p>
<p>Definition at line <b>75</b> of file <b>rte_port_ring.h</b>.</p> <h3>#define rte_port_ring_multi_writer_nodrop_params <b>rte_port_ring_writer_nodrop_params</b></h3>
<p>ring_multi_writer_nodrop port parameters</p>
<p>Definition at line <b>81</b> of file <b>rte_port_ring.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct <b>rte_port_in_ops</b> rte_port_ring_reader_ops [extern]</h3>
<p>ring_reader port operations</p> <h3>struct <b>rte_port_out_ops</b> rte_port_ring_writer_ops [extern]</h3>
<p>ring_writer port operations</p> <h3>struct <b>rte_port_out_ops</b> rte_port_ring_writer_nodrop_ops [extern]</h3>
<p>ring_writer_nodrop port operations</p> <h3>struct <b>rte_port_in_ops</b> rte_port_ring_multi_reader_ops [extern]</h3>
<p>ring_multi_reader port operations</p> <h3>struct <b>rte_port_out_ops</b> rte_port_ring_multi_writer_ops [extern]</h3>
<p>ring_multi_writer port operations</p> <h3>struct <b>rte_port_out_ops</b> rte_port_ring_multi_writer_nodrop_ops [extern]</h3>
<p>ring_multi_writer_nodrop port operations</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
