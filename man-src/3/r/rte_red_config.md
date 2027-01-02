---
title: "rte_red_config(3)"
name: "rte_red_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_red_config/"
description: "rte_red_config"
---

<p>rte_red_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_red.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t min_th uint32_t max_th uint32_t pa_const uint8_t maxp_inv uint8_t wq_log2</p><h2>Detailed Description</h2>
<p>RED configuration parameters</p>
<p>Definition at line <b>55</b> of file <b>rte_red.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t min_th</h3>
<p>min_th scaled in fixed-point format</p>
<p>Definition at line <b>56</b> of file <b>rte_red.h</b>.</p> <h3>uint32_t max_th</h3>
<p>max_th scaled in fixed-point format</p>
<p>Definition at line <b>57</b> of file <b>rte_red.h</b>.</p> <h3>uint32_t pa_const</h3>
<p>Precomputed constant value used for pa calculation (scaled in fixed-point format)</p>
<p>Definition at line <b>58</b> of file <b>rte_red.h</b>.</p> <h3>uint8_t maxp_inv</h3>
<p>maxp_inv</p>
<p>Definition at line <b>59</b> of file <b>rte_red.h</b>.</p> <h3>uint8_t wq_log2</h3>
<p>wq_log2</p>
<p>Definition at line <b>60</b> of file <b>rte_red.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
