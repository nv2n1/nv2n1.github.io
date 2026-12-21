---

title: "malloc_usable_size(3)"
name: "malloc_usable_size"
section: "3"
letter: "m"
url: "/docs/linux/man/3-malloc_usable_size/"
description: "malloc_usable_size – obtain size of block of memory allocated from heap"
---

<p>malloc_usable_size – obtain size of block of memory allocated from heap</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;malloc.h&gt;
size_t malloc_usable_size(void *_Nullable ptr);</code></pre><h2>DESCRIPTION</h2>
<p>This function can be used for diagnostics or statistics about allocations from <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) or a related function.</p> <h2>RETURN VALUE</h2>
<p><b>malloc_usable_size</b>() returns a value no less than the size of the block of allocated memory pointed to by <i>ptr</i>. If <i>ptr</i> is NULL, 0 is returned.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>malloc_usable_size ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>CAVEATS</h2>
<p>The value returned by <b>malloc_usable_size</b>() may be greater than the requested size of the allocation because of various internal implementation details, none of which the programmer should rely on. This function is intended to only be used for diagnostics and statistics; writing to the excess memory without first calling <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3) to resize the allocation is not supported. The returned value is only valid at the time of the call.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)</p>
