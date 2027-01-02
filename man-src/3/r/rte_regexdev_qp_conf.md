---
title: "rte_regexdev_qp_conf(3)"
name: "rte_regexdev_qp_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_regexdev_qp_conf/"
description: "rte_regexdev_qp_conf"
---

<p>rte_regexdev_qp_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_regexdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t qp_conf_flags uint16_t nb_desc regexdev_stop_flush_t cb</p><h2>Detailed Description</h2>
<p>RegEx queue pair configuration structure</p>
<p>Definition at line <b>766</b> of file <b>rte_regexdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t qp_conf_flags</h3>
<p>Queue pair config flags, See RTE_REGEX_QUEUE_PAIR_CFG_*</p>
<p>Definition at line <b>767</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t nb_desc</h3>
<p>The number of descriptors to allocate for this queue pair.</p>
<p>Definition at line <b>769</b> of file <b>rte_regexdev.h</b>.</p> <h3><b>regexdev_stop_flush_t</b> cb</h3>
<p>Callback function called during <b>rte_regexdev_stop()</b>, invoked once per flushed regex op. Value NULL is allowed, in which case callback will not be invoked. This function can be used to properly dispose of outstanding regex ops from response queue, for example ops containing memory pointers.</p>
<p><b>See also</b></p>
<p><b>rte_regexdev_stop()</b></p>
<p>Definition at line <b>771</b> of file <b>rte_regexdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
