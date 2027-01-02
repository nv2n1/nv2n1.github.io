---
title: "rte_port_source_params(3)"
name: "rte_port_source_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_source_params/"
description: "rte_port_source_params"
---

<p>rte_port_source_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_source_sink.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_mempool * mempool const char * file_name uint32_t n_bytes_per_pkt</p><h2>Detailed Description</h2>
<p>source port parameters</p>
<p>Definition at line <b>23</b> of file <b>rte_port_source_sink.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_mempool</b>* mempool</h3>
<p>Pre-initialized buffer pool</p>
<p>Definition at line <b>25</b> of file <b>rte_port_source_sink.h</b>.</p> <h3>const char* file_name</h3>
<p>The full path of the pcap file to read packets from</p>
<p>Definition at line <b>28</b> of file <b>rte_port_source_sink.h</b>.</p> <h3>uint32_t n_bytes_per_pkt</h3>
<p>The number of bytes to be read from each packet in the pcap file. If this value is 0, the whole packet is read; if it is bigger than packet size, the generated packets will contain the whole packet</p>
<p>Definition at line <b>33</b> of file <b>rte_port_source_sink.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
