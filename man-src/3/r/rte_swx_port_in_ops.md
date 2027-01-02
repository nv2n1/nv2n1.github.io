---
title: "rte_swx_port_in_ops(3)"
name: "rte_swx_port_in_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_port_in_ops/"
description: "rte_swx_port_in_ops"
---

<p>rte_swx_port_in_ops</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_port.h&gt;</code></pre><h3>Data Fields</h3><p>rte_swx_port_in_create_t create rte_swx_port_in_free_t free rte_swx_port_in_pkt_rx_t pkt_rx rte_swx_port_in_stats_read_t stats_read</p><h2>Detailed Description</h2>
<p>Input port operations.</p>
<p>Definition at line <b>96</b> of file <b>rte_swx_port.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_swx_port_in_create_t</b> create</h3>
<p>Create. Must be non-NULL.</p>
<p>Definition at line <b>98</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>rte_swx_port_in_free_t</b> free</h3>
<p>Free. Must be non-NULL.</p>
<p>Definition at line <b>101</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>rte_swx_port_in_pkt_rx_t</b> pkt_rx</h3>
<p>Packet reception. Must be non-NULL.</p>
<p>Definition at line <b>104</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>rte_swx_port_in_stats_read_t</b> stats_read</h3>
<p>Statistics counters read. Must be non-NULL.</p>
<p>Definition at line <b>107</b> of file <b>rte_swx_port.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
