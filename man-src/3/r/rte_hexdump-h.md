---
title: "rte_hexdump.h(3)"
name: "rte_hexdump-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_hexdump-h/"
description: "rte_hexdump.h"
---

<p>rte_hexdump.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;</code></pre><h3>Functions</h3><pre><code>void rte_hexdump (FILE *f, const char *title, const void *buf, unsigned int len)
void rte_memdump (FILE *f, const char *title, const void *buf, unsigned int len)</code></pre><h2>Detailed Description</h2>
<p>Simple API to dump out memory in a special hex format.</p>
<p>Definition in file <b>rte_hexdump.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_hexdump (FILE * f, const char * title, const void * buf, unsigned int len)</h3>
<p>Dump out memory in a special hex dump format.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output.
<br/>
<i>title</i> If not NULL this string is printed as a header to the output.
<br/>
<i>buf</i> This is the buffer address to print out.
<br/>
<i>len</i> The number of bytes to dump out.</p> <h3>void rte_memdump (FILE * f, const char * title, const void * buf, unsigned int len)</h3>
<p>Dump out memory in a hex format with colons between bytes.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output.
<br/>
<i>title</i> If not NULL this string is printed as a header to the output.
<br/>
<i>buf</i> This is the buffer address to print out.
<br/>
<i>len</i> The number of bytes to dump out.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
