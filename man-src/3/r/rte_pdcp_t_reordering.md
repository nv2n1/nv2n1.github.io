---
title: "rte_pdcp_t_reordering(3)"
name: "rte_pdcp_t_reordering"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pdcp_t_reordering/"
description: "rte_pdcp_t_reordering"
---

<p>rte_pdcp_t_reordering</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pdcp.h&gt;</code></pre><h3>Data Fields</h3><p>void * timer void * args rte_pdcp_t_reordering_start_cb_t start rte_pdcp_t_reordering_stop_cb_t stop</p><h2>Detailed Description</h2>
<p>PDCP t-Reordering timer interface</p>

<p>Configuration provided by user, that PDCP library will invoke according to timer behaviour.</p>
<p>Definition at line <b>102</b> of file <b>rte_pdcp.h</b>.</p> <h2>Field Documentation</h2> <h3>void* timer</h3>
<p>Timer pointer, to be used in callback functions.</p>
<p>Definition at line <b>104</b> of file <b>rte_pdcp.h</b>.</p> <h3>void* args</h3>
<p>Timer arguments, to be used in callback functions.</p>
<p>Definition at line <b>106</b> of file <b>rte_pdcp.h</b>.</p> <h3><b>rte_pdcp_t_reordering_start_cb_t</b> start</h3>
<p>Timer start callback handle.</p>
<p>Definition at line <b>108</b> of file <b>rte_pdcp.h</b>.</p> <h3><b>rte_pdcp_t_reordering_stop_cb_t</b> stop</h3>
<p>Timer stop callback handle.</p>
<p>Definition at line <b>110</b> of file <b>rte_pdcp.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
