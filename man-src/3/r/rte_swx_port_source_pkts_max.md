---
title: "RTE_SWX_PORT_SOURCE_PKTS_MAX(3)"
name: "rte_swx_port_source_pkts_max"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_port_source_pkts_max/"
description: "rte_swx_port_source_sink.h"
---

<p>rte_swx_port_source_sink.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include 'rte_swx_port.h'</code></pre><h3>Data Structures</h3><p>struct rte_swx_port_source_params struct rte_swx_port_sink_params</p><h3>Macros</h3><pre><code>#define RTE_SWX_PORT_SOURCE_PKTS_MAX 1024</code></pre><h3>Variables</h3><p>struct rte_swx_port_in_ops rte_swx_port_source_ops struct rte_swx_port_out_ops rte_swx_port_sink_ops</p><h2>Detailed Description</h2>
<p>RTE SWX Source and Sink Ports</p>
<p>Definition in file <b>rte_swx_port_source_sink.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_SWX_PORT_SOURCE_PKTS_MAX 1024</h3>
<p>Maximum number of packets to read from the PCAP file.</p>
<p>Definition at line <b>20</b> of file <b>rte_swx_port_source_sink.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct <b>rte_swx_port_in_ops</b> rte_swx_port_source_ops [extern]</h3>
<p>Source port operations.</p> <h3>struct <b>rte_swx_port_out_ops</b> rte_swx_port_sink_ops [extern]</h3>
<p>Sink port operations.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
