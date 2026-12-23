---
title: "vaprintf(3)"
name: "vaprintf"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vaprintf/"
description: "aprintf, vaprintf – allocate and print formatted string"
---

<p>aprintf, vaprintf – allocate and print formatted string</p> <h2>LIBRARY</h2>
<p>gnulib - The GNU Portability Library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
char *aprintf(const char *restrict fmt, ...);
char *vaprintf(const char *restrict fmt, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>aprintf</b>() and <b>vaprintf</b>() are analogs of <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) and <b><a href="/docs/linux/man/3-vsprintf/">vsprintf</a></b>(3), except that their output is written in a space allocated as if by a call to <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p>
<p>This pointer should be passed to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) to release the allocated storage when it is no longer needed.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a pointer to the first character of the formatted string. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) and <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>aprintf (), vaprintf ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>gnulib 202607.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3), <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3), <b><a href="/docs/linux/man/3-asprintf/">asprintf</a></b>(3)</p>
