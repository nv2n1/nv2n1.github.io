---
title: "rte_port_source_sink.h(3)"
name: "rte_port_source_sink-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_source_sink-h/"
description: "rte_port_source_sink.h"
---

<p>rte_port_source_sink.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include 'rte_port.h'</code></pre><h3>Data Structures</h3><p>struct rte_port_source_params struct rte_port_sink_params</p><h3>Variables</h3><p>struct rte_port_in_ops rte_port_source_ops struct rte_port_out_ops rte_port_sink_ops</p><h2>Detailed Description</h2>
<p>RTE Port Source/Sink</p>

<p>source: input port that can be used to generate packets sink: output port that drops all packets written to it</p>
<p>Definition in file <b>rte_port_source_sink.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct <b>rte_port_in_ops</b> rte_port_source_ops [extern]</h3>
<p>source port operations</p> <h3>struct <b>rte_port_out_ops</b> rte_port_sink_ops [extern]</h3>
<p>sink port operations</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
