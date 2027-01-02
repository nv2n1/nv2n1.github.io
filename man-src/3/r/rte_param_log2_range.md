---
title: "rte_param_log2_range(3)"
name: "rte_param_log2_range"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_param_log2_range/"
description: "rte_param_log2_range"
---

<p>rte_param_log2_range</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compressdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t min uint8_t max uint8_t increment</p><h2>Detailed Description</h2>
<p>Parameter log base 2 range description. Final value will be 2^value.</p>
<p>Definition at line <b>26</b> of file <b>rte_compressdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t min</h3>
<p>Minimum log2 value</p>
<p>Definition at line <b>27</b> of file <b>rte_compressdev.h</b>.</p> <h3>uint8_t max</h3>
<p>Maximum log2 value</p>
<p>Definition at line <b>28</b> of file <b>rte_compressdev.h</b>.</p> <h3>uint8_t increment</h3>
<p>If a range of sizes are supported, this parameter is used to indicate increments in base 2 log byte value that are supported between the minimum and maximum</p>
<p>Definition at line <b>29</b> of file <b>rte_compressdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
