---
title: "vasprintf(3)"
name: "vasprintf"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vasprintf/"
description: "asprintf, vasprintf – print to allocated string"
---

<p>asprintf, vasprintf – print to allocated string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;stdio.h&gt;
int asprintf(char **restrict strp, const char *restrict fmt, ...);
int vasprintf(char **restrict strp, const char *restrict fmt,
              va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>asprintf</b>() and <b>vasprintf</b>() are analogs of <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) and <b><a href="/docs/linux/man/3-vsprintf/">vsprintf</a></b>(3), except that they allocate a string large enough to hold the output including the terminating null byte ('\0'), and return a pointer to it via the first argument. This pointer should be passed to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) to release the allocated storage when it is no longer needed.</p> <h2>RETURN VALUE</h2>
<p>When successful, these functions return the number of bytes printed, just like <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3). On error, -1 is returned, <i>errno</i> is set to indicate the error, and the contents of <i>strp</i> are undefined.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) and <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>asprintf (), vasprintf ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The FreeBSD implementation sets <i>strp</i> to NULL on error.</p> <h2>STANDARDS</h2>
<p>GNU, BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)</p>
