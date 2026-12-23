---
title: "strnul(3)"
name: "strnul"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strnul/"
description: "strnul – string search NUL"
---

<p>strnul – string search NUL</p> <h2>LIBRARY</h2>
<p>gnulib - The GNU Portability Library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *strnul(char *s);
const char *strnul(const char *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>strnul</b>() calculates the position of the terminating null byte ('\0') in the string pointed to by <i>s</i>.</p>
<p>It is equivalent to both of the following expressions:</p>

<pre>s + strlen(s)
strchr(s, '\0')
</pre><h2>RETURN VALUE</h2>
<p><b>strnul</b>() returns a pointer to the terminating null byte in the string pointed to by <i>s</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strnul ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>gnulib 202607.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strlen/">strlen</a></b>(3), <b><a href="/docs/linux/man/3-strchr/">strchr</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3)</p>
