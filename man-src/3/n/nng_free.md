---
title: "nng_free(3)"
name: "nng_free"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_free/"
description: "nng_free – free memory"
---

<p>nng_free – free memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_free(void *ptr, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_free() function deallocates a memory region of size <i>size</i>, that was previously allocated by nng_alloc() or nng_recv() with the NNG_FLAG_ALLOC flag.</p>

<p><br/>
<b>Important</b></p><p>It is very important that <i>size</i> match the allocation size <br/> used to allocate the memory.</p>
 
<p><br/>
<b>Important</b></p><p>Do not attempt to use this function to deallocate memory <br/> obtained by a call to the system malloc() or calloc() functions, or the C++ new operator. Doing so may result in unpredictable behavior, including corruption of application memory.</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_alloc(3), nng_recv(3), nng(7)</p>
