---
title: "rte_timer(3)"
name: "rte_timer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_timer/"
description: "rte_timer"
---

<p>rte_timer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_timer.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t expire volatile union rte_timer_status status uint64_t period rte_timer_cb_t f void * arg</p><h2>Detailed Description</h2>
<p>A structure describing a timer in RTE.</p>
<p>Definition at line <b>98</b> of file <b>rte_timer.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t expire</h3>
<p>Time when timer expire.</p>
<p>Definition at line <b>100</b> of file <b>rte_timer.h</b>.</p> <h3>volatile union <b>rte_timer_status</b> status</h3>
<p>Status of timer.</p>
<p>Definition at line <b>102</b> of file <b>rte_timer.h</b>.</p> <h3>uint64_t period</h3>
<p>Period of timer (0 if not periodic).</p>
<p>Definition at line <b>103</b> of file <b>rte_timer.h</b>.</p> <h3><b>rte_timer_cb_t</b> f</h3>
<p>Callback function.</p>
<p>Definition at line <b>104</b> of file <b>rte_timer.h</b>.</p> <h3>void* arg</h3>
<p>Argument to callback function.</p>
<p>Definition at line <b>105</b> of file <b>rte_timer.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
