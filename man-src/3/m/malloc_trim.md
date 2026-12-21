---

title: "malloc_trim(3)"
name: "malloc_trim"
section: "3"
letter: "m"
url: "/docs/linux/man/3-malloc_trim/"
description: "malloc_trim – release free memory from the heap"
---

<p>malloc_trim – release free memory from the heap</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;malloc.h&gt;
int malloc_trim(size_t pad);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>malloc_trim</b>() function attempts to release free memory from the heap (by calling <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2) or <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) with suitable arguments).</p>
<p>The <i>pad</i> argument specifies the amount of free space to leave untrimmed at the top of the heap. If this argument is 0, only the minimum amount of memory is maintained at the top of the heap (i.e., one page or less). A nonzero argument can be used to maintain some trailing space at the top of the heap in order to allow future allocations to be made without having to extend the heap with <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>The <b>malloc_trim</b>() function returns 1 if memory was actually released back to the system, or 0 if it was not possible to release any memory.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>malloc_trim ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>VERSIONS</h2>
<p>glibc 2.0.</p> <h2>NOTES</h2>
<p>Only the main heap (using <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2)) honors the <i>pad</i> argument; thread heaps do not.</p>
<p>Since glibc 2.8 this function frees memory in all arenas and in all chunks with whole free pages.</p>
<p>Before glibc 2.8 this function only freed memory at the top of the heap in the main arena.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3)</p>
