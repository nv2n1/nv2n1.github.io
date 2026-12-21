---

title: "bcopy(3)"
name: "bcopy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bcopy/"
description: "bcopy – byte copy"
---

<p>bcopy – byte copy</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;strings.h&gt;
[[deprecated]] void bcopy(size_t n;
                          const void src[n], void dest[n], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>bcopy</b>() function copies <i>n</i> bytes from <i>src</i> to <i>dest</i>. The result is correct, even when both areas overlap.</p> <h2>RETURN VALUE</h2>
<p>None.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>bcopy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD.</p>
<p>Marked as LEGACY in POSIX.1-2001: use <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3) or <b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3) in new programs. Note that the first two arguments are interchanged for <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3) and <b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3). POSIX.1-2008 removes the specification of <b>bcopy</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-bstring/">bstring</a></b>(3), <b><a href="/docs/linux/man/3-memccpy/">memccpy</a></b>(3), <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), <b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3), <b><a href="/docs/linux/man/3-strcpy/">strcpy</a></b>(3), <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3)</p>
