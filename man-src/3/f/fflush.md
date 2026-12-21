---

title: "fflush(3)"
name: "fflush"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fflush/"
description: "fflush – flush a stream"
---

<p>fflush – flush a stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int fflush(FILE *_Nullable stream);</code></pre><h2>DESCRIPTION</h2>
<p>For output streams, <b>fflush</b>() forces a write of all user-space buffered data for the given output or update <i>stream</i> via the stream's underlying write function.</p>
<p>For input streams associated with seekable files (e.g., disk files, but not pipes or terminals), <b>fflush</b>() discards any buffered data that has been fetched from the underlying file, but has not been consumed by the application.</p>
<p>The open status of the stream is unaffected.</p>
<p>If the <i>stream</i> argument is NULL, <b>fflush</b>() flushes <i>all</i> open output streams.</p>
<p>For a nonlocking counterpart, see <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion 0 is returned. Otherwise, <b>EOF</b> is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>stream</i> is not an open stream, or is not open for writing.</dd>
</dl>
<p>The function <b>fflush</b>() may also fail and set <i>errno</i> for any of the errors specified for <b><a href="/docs/linux/man/2-write/">write</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fflush ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-2001, POSIX.1-2008.</p>
<p>POSIX.1-2001 did not specify the behavior for flushing of input streams, but the behavior is specified in POSIX.1-2008.</p> <h2>NOTES</h2>
<p>Note that <b>fflush</b>() flushes only the user-space buffers provided by the C library. To ensure that the data is physically stored on disk the kernel buffers must be flushed too, for example, with <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2) or <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3), <b><a href="/docs/linux/man/3-fileno/">fileno</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-fpurge/">fpurge</a></b>(3), <b><a href="/docs/linux/man/3-setbuf/">setbuf</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>
