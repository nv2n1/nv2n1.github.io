---
title: "rte_tm_red_params(3)"
name: "rte_tm_red_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tm_red_params/"
description: "rte_tm_red_params"
---

<p>rte_tm_red_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_tm.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t min_th uint64_t max_th uint16_t maxp_inv uint16_t wq_log2</p><h2>Detailed Description</h2>
<p>Random Early Detection (RED) profile</p>
<p>Definition at line <b>964</b> of file <b>rte_tm.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t min_th</h3>
<p>Minimum queue threshold</p>
<p>Definition at line <b>966</b> of file <b>rte_tm.h</b>.</p> <h3>uint64_t max_th</h3>
<p>Maximum queue threshold</p>
<p>Definition at line <b>969</b> of file <b>rte_tm.h</b>.</p> <h3>uint16_t maxp_inv</h3>
<p>Inverse of packet marking probability maximum value (maxp), i.e. maxp_inv = 1 / maxp</p>
<p>Definition at line <b>974</b> of file <b>rte_tm.h</b>.</p> <h3>uint16_t wq_log2</h3>
<p>Negated log2 of queue weight (wq), i.e. wq = 1 / (2 ^ wq_log2)</p>
<p>Definition at line <b>977</b> of file <b>rte_tm.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
