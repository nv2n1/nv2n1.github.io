---
title: "rte_ml_dev_qp_conf(3)"
name: "rte_ml_dev_qp_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ml_dev_qp_conf/"
description: "rte_ml_dev_qp_conf"
---

<p>rte_ml_dev_qp_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mldev.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t nb_desc rte_ml_dev_stop_flush_t cb</p><h2>Detailed Description</h2>
<p>ML device queue pair configuration structure.</p>
<p>Definition at line <b>305</b> of file <b>rte_mldev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t nb_desc</h3>
<p>Number of descriptors per queue pair. This value cannot exceed the max_desc which previously provided in struct <b>rte_ml_dev_info</b>:max_desc</p>
<p>Definition at line <b>306</b> of file <b>rte_mldev.h</b>.</p> <h3><b>rte_ml_dev_stop_flush_t</b> cb</h3>
<p>Callback function called during <b>rte_ml_dev_stop()</b>, invoked once per active ML op. Value NULL is allowed, in which case callback will not be invoked. This function can be used to properly dispose of outstanding ML ops from all queue pairs, for example ops containing memory pointers.</p>
<p><b>See also</b></p>
<p><b>rte_ml_dev_stop()</b></p>
<p>Definition at line <b>311</b> of file <b>rte_mldev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
