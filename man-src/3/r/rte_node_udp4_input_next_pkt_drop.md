---
title: "RTE_NODE_UDP4_INPUT_NEXT_PKT_DROP(3)"
name: "rte_node_udp4_input_next_pkt_drop"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_node_udp4_input_next_pkt_drop/"
description: "rte_node_udp4_input_api.h"
---

<p>rte_node_udp4_input_api.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;
#include 'rte_graph.h'</code></pre><h3>Enumerations</h3><p>enum rte_node_udp4_input_next { RTE_NODE_UDP4_INPUT_NEXT_PKT_DROP }</p><h3>Functions</h3><pre><code>__rte_experimental int rte_node_udp4_usr_node_add (const char *usr_node)
__rte_experimental int rte_node_udp4_dst_port_add (uint32_t dst_port, rte_edge_t next_node)</code></pre><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> All functions in this file may be changed or removed without prior notice.</p>
<p>This API allows to control path functions of udp4_* nodes like udp4_input.</p>
<p>Definition in file <b>rte_node_udp4_input_api.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_node_udp4_input_next</b></h3>
<p>UDP4 lookup next nodes.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_NODE_UDP4_INPUT_NEXT_PKT_DROP </i></b></dt> 
<dd>Packet drop node.</dd>
</dl>
<p>Definition at line <b>30</b> of file <b>rte_node_udp4_input_api.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_node_udp4_usr_node_add (const char * usr_node)</h3>
<p>Add usr node to receive udp4 frames.</p>

<p><b>Parameters</b></p>
<p><i>usr_node</i> Node registered by user to receive data.</p> <h3>__rte_experimental int rte_node_udp4_dst_port_add (uint32_t dst_port, <b>rte_edge_t</b> next_node)</h3>
<p>Add udpv4 dst_port to lookup table.</p>

<p><b>Parameters</b></p>
<p><i>dst_port</i> Dst Port of packet to be added for consumption.
<br/>
<i>next_node</i> Next node packet to be added for consumption.</p>
<p><b>Returns</b></p>
<p>0 on success, negative otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
