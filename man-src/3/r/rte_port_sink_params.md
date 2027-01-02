---
title: "rte_port_sink_params(3)"
name: "rte_port_sink_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_sink_params/"
description: "rte_port_sink_params"
---

<p>rte_port_sink_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_source_sink.h&gt;</code></pre><h3>Data Fields</h3><p>const char * file_name uint32_t max_n_pkts</p><h2>Detailed Description</h2>
<p>sink port parameters</p>
<p>Definition at line <b>40</b> of file <b>rte_port_source_sink.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* file_name</h3>
<p>The full path of the pcap file to write the packets to</p>
<p>Definition at line <b>42</b> of file <b>rte_port_source_sink.h</b>.</p> <h3>uint32_t max_n_pkts</h3>
<p>The maximum number of packets write to the pcap file. If this value is 0, the &quot;infinite&quot; write will be carried out.</p>
<p>Definition at line <b>47</b> of file <b>rte_port_source_sink.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
