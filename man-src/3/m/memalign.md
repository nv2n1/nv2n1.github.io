---

title: "memalign(3)"
name: "memalign"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memalign/"
description: "memalign – memory aligned allocate"
---

<p>memalign – memory aligned allocate</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;malloc.h&gt;
[[deprecated]] void *memalign(size_t alignment, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p><b>memalign</b>() is equivalent to <b><a href="/docs/linux/man/3-aligned_alloc/">aligned_alloc</a></b>(3), except for the CAVEATS documented below.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>memalign ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On some systems <b>memalign</b>() is declared in <i>&lt;stdlib.h&gt;</i> instead of <i>&lt;malloc.h&gt;</i>.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>glibc 2.0. SunOS 4.1.3.</p> <h2>CAVEATS</h2>
<p><b>memalign</b>() may not check that the <i>alignment</i> argument is correct.</p>
<p>Some systems provide no way to reclaim memory allocated with <b>memalign</b>() (because one can pass to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) only a pointer obtained from <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), while, for example, <b>memalign</b>() would call <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) and then align the obtained value). The glibc implementation allows memory obtained from <b>memalign</b>() to be reclaimed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-aligned_alloc/">aligned_alloc</a></b>(3)</p>
