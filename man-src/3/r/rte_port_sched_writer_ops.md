---
title: "rte_port_sched_writer_ops(3)"
name: "rte_port_sched_writer_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_sched_writer_ops/"
description: "rte_port_sched.h"
---

<p>rte_port_sched.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_sched.h&gt;
#include 'rte_port.h'</code></pre><h3>Data Structures</h3><p>struct rte_port_sched_reader_params struct rte_port_sched_writer_params</p><h3>Variables</h3><p>struct rte_port_in_ops rte_port_sched_reader_ops struct rte_port_out_ops rte_port_sched_writer_ops</p><h2>Detailed Description</h2>
<p>RTE Port Hierarchical Scheduler</p>

<p>sched_reader: input port built on top of pre-initialized rte_sched_port sched_writer: output port built on top of pre-initialized rte_sched_port</p>
<p>Definition in file <b>rte_port_sched.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct <b>rte_port_in_ops</b> rte_port_sched_reader_ops [extern]</h3>
<p>sched_reader port operations</p> <h3>struct <b>rte_port_out_ops</b> rte_port_sched_writer_ops [extern]</h3>
<p>sched_writer port operations</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
