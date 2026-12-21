---

title: "memccpy(3)"
name: "memccpy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memccpy/"
description: "memccpy – memory until-and-including-character copy"
---

<p>memccpy – memory until-and-including-character copy</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
void *memccpy(size_t n;
              void dest[restrict n], const void src[restrict n],
              int c, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>memccpy</b>() function copies no more than <i>n</i> bytes from memory area <i>src</i> to memory area <i>dest</i>, stopping when the character <i>c</i> is found (<i>c</i> is copied).</p>
<p>If the memory areas overlap, the results are undefined.</p> <h2>RETURN VALUE</h2>
<p>The <b>memccpy</b>() function returns a pointer to the next character in <i>dest</i> after <i>c</i>, or NULL if <i>c</i> was not found in the first <i>n</i> characters of <i>src</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>memccpy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>CAVEATS</h2>
<p>This function has recently (since C23) started being misused for copying strings with truncation. That's not its intended use, and is most likely to result in bugs if used for that. This function was designed for the quite different (and niche) task of implementing <b><a href="/docs/linux/man/3-fgets/">fgets</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head)</p>
