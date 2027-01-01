---
title: "rte_cman_red_params(3)"
name: "rte_cman_red_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cman_red_params/"
description: "rte_cman_red_params"
---

<p>rte_cman_red_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_cman.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t min_th uint8_t max_th uint16_t maxp_inv</p><h2>Detailed Description</h2>
<p>RED based congestion management configuration parameters.</p>
<p>Definition at line <b>30</b> of file <b>rte_cman.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t min_th</h3>
<p>Minimum threshold (min_th) value</p>

<p>Value expressed as percentage. Value must be in 0 to 100(inclusive).</p>
<p>Definition at line <b>36</b> of file <b>rte_cman.h</b>.</p> <h3>uint8_t max_th</h3>
<p>Maximum threshold (max_th) value</p>

<p>Value expressed as percentage. Value must be in 0 to 100(inclusive).</p>
<p>Definition at line <b>42</b> of file <b>rte_cman.h</b>.</p> <h3>uint16_t maxp_inv</h3>
<p>Inverse of packet marking probability maximum value (maxp = 1 / maxp_inv)</p>
<p>Definition at line <b>44</b> of file <b>rte_cman.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
