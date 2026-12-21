---

title: "fsetpos(3)"
name: "fsetpos"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fsetpos/"
description: "fgetpos, fseek, fsetpos, ftell, rewind – reposition a stream"
---

<p>fgetpos, fseek, fsetpos, ftell, rewind – reposition a stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int fseek(FILE *stream, long offset, int whence);
long ftell(FILE *stream);
void rewind(FILE *stream);
int fgetpos(FILE *restrict stream, fpos_t *restrict pos);
int fsetpos(FILE *stream, const fpos_t *pos);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fseek</b>() function sets the file position indicator for the stream pointed to by <i>stream</i>. The new position, measured in bytes, is obtained by adding <i>offset</i> bytes to the position specified by <i>whence</i>. If <i>whence</i> is set to <b>SEEK_SET</b>, <b>SEEK_CUR</b>, or <b>SEEK_END</b>, the offset is relative to the start of the file, the current position indicator, or end-of-file, respectively. A successful call to the <b>fseek</b>() function clears the end-of-file indicator for the stream and undoes any effects of the <b><a href="/docs/linux/man/3-ungetc/">ungetc</a></b>(3) function on the same stream.</p>
<p>The <b>ftell</b>() function obtains the current value of the file position indicator for the stream pointed to by <i>stream</i>.</p>
<p>The <b>rewind</b>() function sets the file position indicator for the stream pointed to by <i>stream</i> to the beginning of the file. It is equivalent to:</p>

<p>(void) fseek(stream, 0L, SEEK_SET)</p>
<p>except that the error indicator for the stream is also cleared (see <b><a href="/docs/linux/man/3-clearerr/">clearerr</a></b>(3)).</p>
<p>The <b>fgetpos</b>() and <b>fsetpos</b>() functions are alternate interfaces equivalent to <b>ftell</b>() and <b>fseek</b>() (with <i>whence</i> set to <b>SEEK_SET</b>), setting and storing the current value of the file offset into or from the object referenced by <i>pos</i>. On some non-UNIX systems, an <i>fpos_t</i> object may be a complex object and these routines may be the only way to portably reposition a text stream.</p>
<p>If the stream refers to a regular file and the resulting stream offset is beyond the size of the file, subsequent writes will extend the file with a hole, up to the offset, before committing any data. See <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) for details on file seeking semantics.</p> <h2>RETURN VALUE</h2>
<p>The <b>rewind</b>() function returns no value. Upon successful completion, <b>fgetpos</b>(), <b>fseek</b>(), <b>fsetpos</b>() return 0, and <b>ftell</b>() returns the current offset. Otherwise, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>whence</i> argument to <b>fseek</b>() was not <b>SEEK_SET</b>, <b>SEEK_END</b>, or <b>SEEK_CUR</b>. Or: the resulting file offset would be negative.</dd> 
<dt><b>ESPIPE</b></dt> 
<dd>The file descriptor underlying <i>stream</i> is not seekable (e.g., it refers to a pipe, FIFO, or socket).</dd>
</dl>
<p>The functions <b>fgetpos</b>(), <b>fseek</b>(), <b>fsetpos</b>(), and <b>ftell</b>() may also fail and set <i>errno</i> for any of the errors specified for the routines <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3), <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), and <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fseek (), ftell (), rewind (), fgetpos (), fsetpos ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), <b><a href="/docs/linux/man/3-fseeko/">fseeko</a></b>(3)</p>
