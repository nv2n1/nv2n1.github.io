---
title: "memeq(3)"
name: "memeq"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memeq/"
description: "memeq – memory equal"
---

<p>memeq – memory equal</p> <h2>LIBRARY</h2>
<p>gnulib - The GNU Portability Library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
bool memeq(const void *m1, const void *m2, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p><b>memeq</b>() determines whether the first <i>n</i> bytes of the memory areas pointed to by <i>m1</i> and <i>m2</i> are equal.</p> <h2>RETURN VALUE</h2>
<p><b>memeq</b>() returns true if and only if the first <i>n</i> bytes of the memory areas pointed to by <i>m1</i> and <i>m2</i> are equal.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>memeq ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>gnulib 202601.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-string/">string</a></b>(3)</p>
