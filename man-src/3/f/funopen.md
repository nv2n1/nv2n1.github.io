---

title: "funopen(3)"
name: "funopen"
section: "3"
letter: "f"
url: "/docs/linux/man/3-funopen/"
description: "funopen, fropen, fwopen – open a stream"
---

<p><code>funopen</code>, <code>fropen</code>, <code>fwopen</code> – open a stream</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt; (See libbsd(7) for include usage.)
FILE *
funopen(const void *cookie, int (*readfn)(void *, char *, int), int (*writefn)(void *, const char *, int), off_t (*seekfn)(void *, off_t, int), int (*closefn)(void *));
FILE *
fropen(void *cookie, int (*readfn)(void *, char *, int));
FILE *
fwopen(void *cookie, int (*writefn)(void *, const char *, int));</code></pre><h2>DESCRIPTION</h2>
<p>The <code>funopen</code>() function associates a stream with up to four “I/O functions”. Either <var>readfn</var> or <var>writefn</var> must be specified; the others can be given as an appropriately-typed <code>NULL</code> pointer. These I/O functions will be used to read, write, seek and close the new stream.</p>
<p>In general, omitting a function means that any attempt to perform the associated operation on the resulting stream will fail. If the close function is omitted, closing the stream will flush any buffered output and then succeed.</p>
<p>The calling conventions of <var>readfn</var>, <var>writefn</var>, <var>seekfn</var> and <var>closefn</var> must match those, respectively, of <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), <a href="/docs/linux/man/2-lseek/">lseek</a>(2), and <a href="/docs/linux/man/2-close/">close</a>(2) with the single exception that they are passed the <var>cookie</var> argument specified to <code>funopen</code>() in place of the traditional file descriptor argument.</p>
<p>Read and write I/O functions are allowed to change the underlying buffer on fully buffered or line buffered streams by calling <a href="/docs/linux/man/3-setvbuf/">setvbuf</a>(3). They are also not required to completely fill or empty the buffer. They are not, however, allowed to change streams from unbuffered to buffered or to change the state of the line buffering flag. They must also be prepared to have read or write calls occur on buffers other than the one most recently specified.</p>
<p>All user I/O functions can report an error by returning -1. Additionally, all of the functions should set the external variable <var>errno</var> appropriately if an error occurs.</p>
<p>An error on <code>closefn</code>() does not keep the stream open.</p>
<p>As a convenience, the include file <code>&lt;stdio.h&gt;</code> defines the macros <code>fropen</code>() and <code>fwopen</code>() as calls to <code>funopen</code>() with only a read or write function specified.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>funopen</code>() returns a <code>FILE</code> pointer. Otherwise, <code>NULL</code> is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <code>funopen</code>() function was called without either a read or write function. The <code>funopen</code>() function may also fail and set <var>errno</var> for any of the errors specified for the routine <a href="/docs/linux/man/3-malloc/">malloc</a>(3).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-fcntl/">fcntl</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/3-fclose/">fclose</a>(3), <a href="/docs/linux/man/3-fopen/">fopen</a>(3), <a href="/docs/linux/man/3-fseek/">fseek</a>(3), <a href="/docs/linux/man/3-setbuf/">setbuf</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>funopen</code>() functions first appeared in 4.4BSD.</p> <h2>BUGS</h2>
<p>The <code>funopen</code>() function may not be portable to systems other than BSD, glibc- and musl-based ones (as the libbsd implementation is only provided when the system has <code>fopencookie</code>() available).</p>
<p>On FreeBSD, OpenBSD and DragonFly the <code>funopen</code>() interface erroneously assumes that <var>fpos_t</var> is an integral type, and uses it in the <var>seekfn</var> hook; but because code using a <var>seekfn</var> hook will fail to build on systems where <var>fpos_t</var> is a struct, and it will need to be slightly fixed anyway, the implementation provided by libbsd (in the same way as NetBSD) uses the correct <var>off_t</var> types.</p>
