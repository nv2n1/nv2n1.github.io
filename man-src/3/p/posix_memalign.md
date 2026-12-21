---
title: "posix_memalign(3)"
name: "posix_memalign"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_memalign/"
description: "posix_memalign – allocate aligned memory"
---

<p>posix_memalign – allocate aligned memory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int posix_memalign(void **memptr, size_t alignment, size_t size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>posix_memalign():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p><b>posix_memalign</b>() allocates <i>size</i> bytes and places the address of the allocated memory in <i>*memptr</i>. The address of the allocated memory will be a multiple of <i>alignment</i>, which must be a power of two and a multiple of <i>sizeof(void *)</i>. This address can later be successfully passed to <b><a href="/docs/linux/man/3-free/">free</a></b>(3). If <i>size</i> is 0, then the value placed in <i>*memptr</i> is either NULL or a unique pointer value.</p>
<p>The memory is not zeroed.</p>
<p><b><a href="/docs/linux/man/3-aligned_alloc/">aligned_alloc</a></b>(3) is a standard function that provides the same functionality, and has a more ergonomic prototype. Use that instead.</p> <h2>RETURN VALUE</h2>
<p><b>posix_memalign</b>() returns zero on success, or one of the error values listed in the next section on failure. The value of <i>errno</i> is not set.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>alignment</i> argument was not a power of two, or was not a multiple of <i>sizeof(void *)</i>.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>posix_memalign ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>glibc 2.1.91. POSIX.1d, POSIX.1-2001.</p> <h2>CAVEATS</h2>
<p>On Linux (and other systems), <b>posix_memalign</b>() does not modify <i>memptr</i> on failure. A requirement standardizing this behavior was added in POSIX.1-2008 TC2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-aligned_alloc/">aligned_alloc</a></b>(3)</p>
