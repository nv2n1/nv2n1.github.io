---

title: "fclose(3)"
name: "fclose"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fclose/"
description: "fclose – close a stream"
---

<p>fclose – close a stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int fclose(FILE *stream);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fclose</b>() function flushes the stream pointed to by <i>stream</i> (writing any buffered output data using <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3)) and closes the underlying file descriptor.</p>
<p>The behaviour of <b>fclose</b>() is undefined if the <i>stream</i> parameter is an illegal pointer, or is a descriptor already passed to a previous invocation of <b>fclose</b>().</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, 0 is returned. Otherwise, <b>EOF</b> is returned and <i>errno</i> is set to indicate the error. In either case, any further access (including another call to <b>fclose</b>()) to the stream results in undefined behavior.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The file descriptor underlying <i>stream</i> is not valid.</dd>
</dl>
<p>The <b>fclose</b>() function may also fail and set <i>errno</i> for any of the errors specified for the routines <b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), or <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fclose ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>Note that <b>fclose</b>() flushes only the user-space buffers provided by the C library. To ensure that the data is physically stored on disk the kernel buffers must be flushed too, for example, with <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2) or <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/3-fcloseall/">fcloseall</a></b>(3), <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3), <b><a href="/docs/linux/man/3-fileno/">fileno</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-setbuf/">setbuf</a></b>(3)</p>
