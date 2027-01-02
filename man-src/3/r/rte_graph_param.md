---
title: "rte_graph_param(3)"
name: "rte_graph_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_graph_param/"
description: "rte_graph_param"
---

<p>rte_graph_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_graph.h&gt;</code></pre><h3>Data Fields</h3><p>int socket_id uint16_t nb_node_patterns const char ** node_patterns bool pcap_enable uint64_t num_pkt_to_capture char * pcap_filename</p><h2>Detailed Description</h2>
<p>Structure to hold configuration parameters for creating the graph.</p>

<p><b>See also</b></p>
<p><b>rte_graph_create()</b></p>
<p>Definition at line <b>168</b> of file <b>rte_graph.h</b>.</p> <h2>Field Documentation</h2> <h3>int socket_id</h3>
<p>Socket id where memory is allocated.</p>
<p>Definition at line <b>169</b> of file <b>rte_graph.h</b>.</p> <h3>uint16_t nb_node_patterns</h3>
<p>Number of node patterns.</p>
<p>Definition at line <b>170</b> of file <b>rte_graph.h</b>.</p> <h3>const char** node_patterns</h3>
<p>Array of node patterns based on shell pattern.</p>
<p>Definition at line <b>171</b> of file <b>rte_graph.h</b>.</p> <h3>bool pcap_enable</h3>
<p>Pcap enable.</p>
<p>Definition at line <b>174</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t num_pkt_to_capture</h3>
<p>Number of packets to capture.</p>
<p>Definition at line <b>175</b> of file <b>rte_graph.h</b>.</p> <h3>char* pcap_filename</h3>
<p>Filename in which packets to be captured.</p>
<p>Definition at line <b>176</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t rsvd</h3>
<p>Reserved for rtc model.</p>
<p>Definition at line <b>180</b> of file <b>rte_graph.h</b>.</p> <h3>uint32_t wq_size_max</h3>
<p>Maximum size of workqueue for dispatch model.</p>
<p>Definition at line <b>183</b> of file <b>rte_graph.h</b>.</p> <h3>uint32_t mp_capacity</h3>
<p>Capacity of memory pool for dispatch model.</p>
<p>Definition at line <b>184</b> of file <b>rte_graph.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
