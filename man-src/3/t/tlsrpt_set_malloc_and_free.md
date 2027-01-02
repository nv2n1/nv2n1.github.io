---
title: "tlsrpt_set_malloc_and_free(3)"
name: "tlsrpt_set_malloc_and_free"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_set_malloc_and_free/"
description: "tlsrpt_set_malloc_and_free – replaces the malloc implementation used within libtlsrpt"
---

<p>tlsrpt_set_malloc_and_free – replaces the malloc implementation used within libtlsrpt</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
void tlsrpt_set_malloc_and_free(void* (*malloc_function)(size_t size), void (*free_function)(void *ptr))</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_set_malloc_and_free function replaces the malloc implementation used within libtlsrpt. The replaced malloc is used within libtlsrpt only to allocate the struct tlsrpt_connection_t and struct tlsrpt_dr_t structures. Other malloc calls from within the C standard library are not affected.</p>

<p><br/>
<b>Note</b></p><p>This function must be called before any of the allocating functions tlsrpt_open and tlsrpt_init_delivery_request is called! Otherwise one malloc implementation tries to free a pointer allocated by a different malloc implementation.</p>
 <h2>RETURN VALUE</h2>
<p>The tlsrpt_set_malloc_and_free function has no return value.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_open[3], man:tlsrpt_init_delivery_request[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
