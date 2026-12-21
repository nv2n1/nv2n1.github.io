---

title: "malloc_stats(3)"
name: "malloc_stats"
section: "3"
letter: "m"
url: "/docs/linux/man/3-malloc_stats/"
description: "malloc_stats – print memory allocation statistics"
---

<p>malloc_stats – print memory allocation statistics</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;malloc.h&gt;
void malloc_stats(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>malloc_stats</b>() function prints (on standard error) statistics about memory allocated by <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) and related functions. For each arena (allocation area), this function prints the total amount of memory allocated and the total number of bytes consumed by in-use allocations. (These two values correspond to the <i>arena</i> and <i>uordblks</i> fields retrieved by <b><a href="/docs/linux/man/3-mallinfo/">mallinfo</a></b>(3).) In addition, the function prints the sum of these two statistics for all arenas, and the maximum number of blocks and bytes that were ever simultaneously allocated using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>malloc_stats ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.0.</p> <h2>NOTES</h2>
<p>More detailed information about memory allocations in the main arena can be obtained using <b><a href="/docs/linux/man/3-mallinfo/">mallinfo</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/3-mallinfo/">mallinfo</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-malloc_info/">malloc_info</a></b>(3), <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3)</p>
