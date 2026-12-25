---

title: "fgetln(3)"
name: "fgetln"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fgetln/"
description: "fgetln – get a line from a stream"
---

<p><code>fgetln</code> – get a line from a stream</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
    (See libbsd(7) for include usage.)
  
  char *
  
  fgetln(FILE
    *stream, size_t
    *len);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fgetln</code>() function returns a pointer to the next line from the stream referenced by <var>stream</var>. This line is <i>not</i> a C string as it does not end with a terminating <code>NUL</code> character. The length of the line, including the final newline, is stored in the memory location to which <var>len</var> points and is guaranteed to be greater than 0 upon successful completion. (Note, however, that if the line is the last in a file that does not end in a newline, the returned text will not contain a newline.)</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion a pointer is returned; this pointer becomes invalid after the next I/O operation on <var>stream</var> (whether successful or not) or as soon as the stream is closed. Otherwise, <code>NULL</code> is returned. The <code>fgetln</code>() function does not distinguish between end-of-file and error; the routines <a href="/docs/linux/man/3-feof/">feof</a>(3) and <a href="/docs/linux/man/3-ferror/">ferror</a>(3) must be used to determine which occurred. If an error occurs, the global variable <var>errno</var> is set to indicate the error. The end-of-file condition is remembered, even on a terminal, and all subsequent attempts to read will return <code>NULL</code> until the condition is cleared with <a href="/docs/linux/man/3-clearerr/">clearerr</a>(3).</p>
<p>The text to which the returned pointer points may be modified, provided that no changes are made beyond the returned size. These changes are lost as soon as the pointer becomes invalid.</p> <h2>ERRORS</h2>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The argument <var>stream</var> is not a stream open for reading.</dd>
</dl>
<p>The <code>fgetln</code>() function may also fail and set <var>errno</var> for any of the errors specified for the routines <a href="/docs/linux/man/3-fflush/">fflush</a>(3), <a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-stat/">stat</a>(2), or <a href="/docs/linux/man/3-realloc/">realloc</a>(3).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ferror/">ferror</a>(3), <a href="/docs/linux/man/3-fgets/">fgets</a>(3), <a href="/docs/linux/man/3-fgetwln/">fgetwln</a>(3bsd), <a href="/docs/linux/man/3-fopen/">fopen</a>(3), <a href="/docs/linux/man/3-putc/">putc</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>fgetln</code>() function first appeared in 4.4BSD.</p>
