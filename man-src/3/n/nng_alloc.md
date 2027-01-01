---
title: "nng_alloc(3)"
name: "nng_alloc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_alloc/"
description: "nng_alloc – allocate memory"
---

<p>nng_alloc – allocate memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void *nng_alloc(size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_alloc() function allocates a contiguous memory region of at least <i>size</i> bytes. The memory will be 64-bit aligned.</p>
<p>The returned memory can be used to hold message buffers, in which case it can be directly passed to nng_send() using the flag NNG_FLAG_ALLOC. Alternatively, it can be freed when no longer needed using nng_free().</p>

<p><br/>
<b>Important</b></p><p>Do not use the system free() function to release this memory. <br/> On some platforms this may work, but it is not guaranteed and may lead to a crash or other undesirable and unpredictable behavior.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns a pointer to the allocated memory on success, and NULL otherwise.</p> <h2>ERRORS</h2>
<p>No errors are returned, but a NULL return value should be treated the same as NNG_ENOMEM.</p> <h2>SEE ALSO</h2>
<p>nng_free(3), nng_send(3), nng_strerror(3), nng(7)</p>
