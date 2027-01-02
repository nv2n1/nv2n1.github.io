---
title: "rte_port_eventdev_writer_nodrop_ops(3)"
name: "rte_port_eventdev_writer_nodrop_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_eventdev_writer_nodrop_ops/"
description: "rte_port_eventdev.h"
---

<p>rte_port_eventdev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_eventdev.h&gt;
#include 'rte_port.h'</code></pre><h3>Data Structures</h3><p>struct rte_port_eventdev_reader_params struct rte_port_eventdev_writer_params struct rte_port_eventdev_writer_nodrop_params</p><h3>Variables</h3><p>struct rte_port_in_ops rte_port_eventdev_reader_ops struct rte_port_out_ops rte_port_eventdev_writer_ops struct rte_port_out_ops rte_port_eventdev_writer_nodrop_ops</p><h2>Detailed Description</h2>
<p>RTE Port Eventdev Interface</p>

<p>eventdev_reader: input port built on top of pre-initialized eventdev interface eventdev_writer: output port built on top of pre-initialized eventdev interface</p>
<p>Definition in file <b>rte_port_eventdev.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct <b>rte_port_in_ops</b> rte_port_eventdev_reader_ops [extern]</h3>
<p>Eventdev_reader port operations.</p> <h3>struct <b>rte_port_out_ops</b> rte_port_eventdev_writer_ops [extern]</h3>
<p>Eventdev_writer port operations.</p> <h3>struct <b>rte_port_out_ops</b> rte_port_eventdev_writer_nodrop_ops [extern]</h3>
<p>Eventdev_writer_nodrop port operations.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
