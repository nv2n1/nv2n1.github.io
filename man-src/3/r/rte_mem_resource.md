---
title: "rte_mem_resource(3)"
name: "rte_mem_resource"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mem_resource/"
description: "rte_mem_resource"
---

<p>rte_mem_resource</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dev.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t phys_addr uint64_t len void * addr</p><h2>Detailed Description</h2>
<p>A generic memory resource representation.</p>
<p>Definition at line <b>55</b> of file <b>rte_dev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t phys_addr</h3>
<p>Physical address, 0 if not resource.</p>
<p>Definition at line <b>56</b> of file <b>rte_dev.h</b>.</p> <h3>uint64_t len</h3>
<p>Length of the resource.</p>
<p>Definition at line <b>57</b> of file <b>rte_dev.h</b>.</p> <h3>void* addr</h3>
<p>Virtual address, NULL when not mapped.</p>
<p>Definition at line <b>58</b> of file <b>rte_dev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
