---
title: "memset_explicit(3)"
name: "memset_explicit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memset_explicit/"
description: "memset_explicit – memory set explicit"
---

<p>memset_explicit – memory set explicit</p> <h2>LIBRARY</h2>
<p>None.</p>
<p><i>It is not yet implemented in glibc.</i></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
void *memset_explicit(size_t n;
                      void a[n], int c, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>This function is similar to <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3), but guarantees that compiler optimizations will not remove the erase operation if the compiler deduces that the operation is &quot;unnecessary&quot;.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>memset_explicit ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C23.</p> <h2>HISTORY</h2>
<p>C23.</p> <h2>CAVEATS</h2>
<p>See <b><a href="/docs/linux/man/3-explicit_bzero/">explicit_bzero</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-bstring/">bstring</a></b>(3), <b>memory.h</b>(3head), <b><a href="/docs/linux/man/3-explicit_bzero/">explicit_bzero</a></b>(3)</p>
