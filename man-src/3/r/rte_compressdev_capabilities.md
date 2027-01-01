---
title: "rte_compressdev_capabilities(3)"
name: "rte_compressdev_capabilities"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_compressdev_capabilities/"
description: "rte_compressdev_capabilities"
---

<p>rte_compressdev_capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compressdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t comp_feature_flags struct rte_param_log2_range window_size</p><h2>Detailed Description</h2>
<p>Structure used to capture a capability of a comp device</p>
<p>Definition at line <b>38</b> of file <b>rte_compressdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t comp_feature_flags</h3>
<p>Bitmask of flags for compression service features</p>
<p>Definition at line <b>41</b> of file <b>rte_compressdev.h</b>.</p> <h3>struct <b>rte_param_log2_range</b> window_size</h3>
<p>Window size range in base two log byte values</p>
<p>Definition at line <b>43</b> of file <b>rte_compressdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
