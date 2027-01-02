---
title: "rte_table_array_params(3)"
name: "rte_table_array_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_array_params/"
description: "rte_table_array_params"
---

<p>rte_table_array_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_array.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t n_entries uint32_t offset</p><h2>Detailed Description</h2>
<p>Array table parameters</p>
<p>Definition at line <b>24</b> of file <b>rte_table_array.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t n_entries</h3>
<p>Number of array entries. Has to be a power of two.</p>
<p>Definition at line <b>26</b> of file <b>rte_table_array.h</b>.</p> <h3>uint32_t offset</h3>
<p>Byte offset within input packet meta-data where lookup key (i.e. the array entry index) is located.</p>
<p>Definition at line <b>30</b> of file <b>rte_table_array.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
