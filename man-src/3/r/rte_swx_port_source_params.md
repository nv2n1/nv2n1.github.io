---
title: "rte_swx_port_source_params(3)"
name: "rte_swx_port_source_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_port_source_params/"
description: "rte_swx_port_source_params"
---

<p>rte_swx_port_source_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_port_source_sink.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_mempool * pool const char * file_name uint64_t n_loops uint32_t n_pkts_max</p><h2>Detailed Description</h2>
<p>Source port creation parameters.</p>
<p>Definition at line <b>24</b> of file <b>rte_swx_port_source_sink.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_mempool</b>* pool</h3>
<p>Buffer pool. Must be valid.</p>
<p>Definition at line <b>26</b> of file <b>rte_swx_port_source_sink.h</b>.</p> <h3>const char* file_name</h3>
<p>Name of a valid PCAP file to read the input packets from.</p>
<p>Definition at line <b>29</b> of file <b>rte_swx_port_source_sink.h</b>.</p> <h3>uint64_t n_loops</h3>
<p>Number of times to loop through the input PCAP file. Loop infinite times when set to 0.</p>
<p>Definition at line <b>34</b> of file <b>rte_swx_port_source_sink.h</b>.</p> <h3>uint32_t n_pkts_max</h3>
<p>Maximum number of packets to read from the PCAP file. When 0, it is internally set to RTE_SWX_PORT_SOURCE_PKTS_MAX. Once read from the PCAP file, the same packets are looped forever.</p>
<p>Definition at line <b>40</b> of file <b>rte_swx_port_source_sink.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
