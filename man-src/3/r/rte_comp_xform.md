---
title: "rte_comp_xform(3)"
name: "rte_comp_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_comp_xform/"
description: "rte_comp_xform"
---

<p>rte_comp_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_comp.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_comp_xform_type type</p><h2>Detailed Description</h2>
<p>Compression transform structure.</p>

<p>This is used to specify the compression transforms required. Each transform structure can hold a single transform, the type field is used to specify which transform is contained within the union.</p>
<p>Definition at line <b>362</b> of file <b>rte_comp.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_comp_xform_type</b> type</h3>
<p>xform type</p>
<p>Definition at line <b>363</b> of file <b>rte_comp.h</b>.</p> <h3>struct <b>rte_comp_compress_xform</b> compress</h3>
<p>xform for compress operation</p>
<p>Definition at line <b>366</b> of file <b>rte_comp.h</b>.</p> <h3>struct <b>rte_comp_decompress_xform</b> decompress</h3>
<p>decompress xform</p>
<p>Definition at line <b>368</b> of file <b>rte_comp.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
