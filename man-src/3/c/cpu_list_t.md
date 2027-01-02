---
title: "cpu_list_t(3)"
name: "cpu_list_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpu_list_t/"
description: "cpu_list_t – a structure that holds a list of processor names"
---

<p>cpu_list_t – a structure that holds a list of processor names</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libcpuid.h&gt;</code></pre><h3>Data Fields</h3><p>int num_entries char ** names</p><h2>Detailed Description</h2>
<p>a structure that holds a list of processor names</p> <h2>Field Documentation</h2> <h3>char** cpu_list_t::names</h3>
<p>Pointers to names. There will be num_entries of them</p> <h3>int cpu_list_t::num_entries</h3>
<p>Number of entries in the list</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libcpuid from the source code.</p>
