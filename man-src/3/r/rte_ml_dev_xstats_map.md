---
title: "rte_ml_dev_xstats_map(3)"
name: "rte_ml_dev_xstats_map"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ml_dev_xstats_map/"
description: "rte_ml_dev_xstats_map"
---

<p>rte_ml_dev_xstats_map</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mldev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t id char name [RTE_ML_STR_MAX]</p><h2>Detailed Description</h2>
<p>A name-key lookup element for extended statistics.</p>

<p>This structure is used to map between names and ID numbers for extended ML device statistics.</p>
<p>Definition at line <b>644</b> of file <b>rte_mldev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t id</h3>
<p>xstat identifier</p>
<p>Definition at line <b>645</b> of file <b>rte_mldev.h</b>.</p> <h3>char name[<b>RTE_ML_STR_MAX</b>]</h3>
<p>xstat name</p>
<p>Definition at line <b>647</b> of file <b>rte_mldev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
