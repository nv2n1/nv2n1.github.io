---
title: "__fpurge(3)"
name: "__fpurge"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__fpurge/"
description: "fpurge, __fpurge – purge a stream"
---

<p>fpurge, __fpurge – purge a stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>/* unsupported */
#include &lt;stdio.h&gt;
int fpurge(FILE *stream);
/* supported */
#include &lt;stdio.h&gt;
#include &lt;stdio_ext.h&gt;
void  __fpurge(FILE *stream);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>fpurge</b>() clears the buffers of the given stream. For output streams this discards any unwritten output. For input streams this discards any input read from the underlying object but not yet obtained via <b><a href="/docs/linux/man/3-getc/">getc</a></b>(3); this includes any text pushed back via <b><a href="/docs/linux/man/3-ungetc/">ungetc</a></b>(3). See also <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3).</p>
<p>The function <b>__fpurge</b>() does precisely the same, but without returning a value.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion <b>fpurge</b>() returns 0. On error, it returns -1 and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>stream</i> is not an open stream.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>__fpurge ()</td> <td>Thread safety</td> <td>MT-Safe race:stream</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>fpurge</b>()</dt> 
<dd>4.4BSD. Not available under Linux.</dd> 
<dt><b>__fpurge</b>()</dt> 
<dd>Solaris, glibc 2.1.95.</dd>
</dl> <h2>NOTES</h2>
<p>Usually it is a mistake to want to discard input buffers.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3), <b><a href="/docs/linux/man/3-setbuf/">setbuf</a></b>(3), <b><a href="/docs/linux/man/3-stdio_ext/">stdio_ext</a></b>(3)</p>
