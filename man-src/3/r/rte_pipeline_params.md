---
title: "rte_pipeline_params(3)"
name: "rte_pipeline_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pipeline_params/"
description: "rte_pipeline_params"
---

<p>rte_pipeline_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pipeline.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name int socket_id uint32_t offset_port_id</p><h2>Detailed Description</h2>
<p>Parameters for pipeline creation</p>
<p>Definition at line <b>71</b> of file <b>rte_pipeline.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Pipeline name</p>
<p>Definition at line <b>73</b> of file <b>rte_pipeline.h</b>.</p> <h3>int socket_id</h3>
<p>CPU socket ID where memory for the pipeline and its elements (ports and tables) should be allocated</p>
<p>Definition at line <b>77</b> of file <b>rte_pipeline.h</b>.</p> <h3>uint32_t offset_port_id</h3>
<p>Offset within packet meta-data to port_id to be used by action &quot;Send packet to output port read from packet meta-data&quot;. Has to be 4-byte aligned.</p>
<p>Definition at line <b>82</b> of file <b>rte_pipeline.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
