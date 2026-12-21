---

title: "aligned_alloc(3)"
name: "aligned_alloc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aligned_alloc/"
description: "aligned_alloc – allocate aligned memory"
---

<p>aligned_alloc – allocate aligned memory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
void *aligned_alloc(size_t alignment, size_t size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>aligned_alloc():</p><pre><code>    _ISOC11_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>aligned_alloc</b>() allocates <i>size</i> bytes and returns a pointer to the allocated memory. The memory address will be a multiple of <i>alignment</i>, which must be a power of two. This address can later be successfully passed to <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p>
<p>The memory is not zeroed.</p> <h2>RETURN VALUE</h2>
<p><b>aligned_alloc</b>() returns a pointer to the allocated memory on success. On error, NULL is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>alignment</i> argument was not a power of two.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>aligned_alloc ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C23, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>glibc 2.16. C11, POSIX.1-2024.</p> <h3>C11</h3>
<p>In C11, the specification of this function had <a href="https://port70.net/~nsz/c/c11/n1570.html#7.22.3.1p2">several issues</a>.</p>
<dl> 
<dt>•</dt> 
<dd><i>size</i> had to be a multiple of <i>alignment</i>. Otherwise, the behavior was undefined.</dd> 
<dt>•</dt> 
<dd>If <i>alignment</i> was not a power of two, the behavior was undefined.</dd>
</dl>
<p><a href="https://www.open-std.org/jtc1/sc22/wg14/www/docs/summary.htm#dr_460">DR460</a> reported both cases of UB as unnecessarily dangerous, and fixed them with a Technical Corrigendum that transformed them into errors.</p>
<p><a href="https://www.open-std.org/jtc1/sc22/wg14/www/docs/n2072.htm">N2072</a> reported that the requirement that <i>size</i> is a multiple of <i>alignment</i> is superfluous, and removed it with a Technical Corrigendum.</p>
<p>C17 incorporates both technical corrigenda. The API has been stable since C17.</p>
<p>glibc initially implemented it as silently aligning as <i>stdc_bit_ceil(alignment)</i> instead of <i>alignment</i>. Since glibc 2.38, it implements the C17 specification.</p>
<p>Some implementations, such as FreeBSD/jemalloc, implement the C17 specification, even though their documentation claims having undefined behavior.</p>
<p>Some implementations, such as OpenBSD, implement C11 amended with DR460, even though their documentation claims having undefined behavior.</p>
<p>No known implementations have exploited the undefined behavior in a more dangerous way. This function should be safe to use.</p> <h2>NOTES</h2>
<p>On many systems there are alignment restrictions, for example, on buffers used for direct block device I/O. POSIX specifies the <i>pathconf(path,_PC_REC_XFER_ALIGN)</i> call that tells what alignment is needed. Now one can use <b>aligned_alloc</b>() to satisfy this requirement.</p>
<p>The glibc <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) always returns 8-byte aligned memory addresses, so this function is needed only if you require larger alignment values.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-brk/">brk</a></b>(2), <b><a href="/docs/linux/man/2-getpagesize/">getpagesize</a></b>(2), <b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)</p>
