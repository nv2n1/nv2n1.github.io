---
title: "rte_fib_conf(3)"
name: "rte_fib_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_fib_conf/"
description: "rte_fib_conf"
---

<p>rte_fib_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_fib.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_fib_type type uint64_t default_nh unsigned int rib_ext_sz unsigned int flags</p><h2>Detailed Description</h2>
<p>FIB configuration structure</p>
<p>Definition at line <b>99</b> of file <b>rte_fib.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_fib_type</b> type</h3>
<p>Type of FIB struct</p>
<p>Definition at line <b>100</b> of file <b>rte_fib.h</b>.</p> <h3>uint64_t default_nh</h3>
<p>Default value returned on lookup if there is no route</p>
<p>Definition at line <b>102</b> of file <b>rte_fib.h</b>.</p> <h3>unsigned int rib_ext_sz</h3>
<p>Size of the node extension in the internal RIB struct</p>
<p>Definition at line <b>105</b> of file <b>rte_fib.h</b>.</p> <h3>unsigned int flags</h3>
<p>Optional feature flags from RTE_FIB_F_*</p>
<p>Definition at line <b>112</b> of file <b>rte_fib.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
