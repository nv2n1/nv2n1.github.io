---
title: "setlinebuf(3)"
name: "setlinebuf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setlinebuf/"
description: "setbuf, setbuffer, setlinebuf, setvbuf – stream buffering operations"
---

<p>setbuf, setbuffer, setlinebuf, setvbuf – stream buffering operations</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int setvbuf(size_t size;
            FILE *restrict stream, char buf[restrict size],
            int mode, size_t size);
void setbuf(FILE *restrict stream, char *restrict buf);
void setbuffer(size_t size;
            FILE *restrict stream, char buf[restrict size],
            size_t size);
void setlinebuf(FILE *stream);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>setbuffer(), setlinebuf():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The three types of buffering available are unbuffered, block buffered, and line buffered. When an output stream is unbuffered, information appears on the destination file or terminal as soon as written; when it is block buffered, many characters are saved up and written as a block; when it is line buffered, characters are saved up until a newline is output or input is read from any stream attached to a terminal device (typically <i>stdin</i>). The function <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3) may be used to force the block out early. (See <b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3).)</p>
<p>Normally, all files are block buffered. If a stream refers to a terminal (as <i>stdout</i> normally does), it is line buffered. The standard error stream <i>stderr</i> is always unbuffered by default.</p>
<p>The <b>setvbuf</b>() function may be used on any open stream to change its buffer. The <i>mode</i> argument must be one of the following three macros:</p> <dl> 
<dt><b>_IONBF</b></dt> 
<dd>unbuffered</dd> 
<dt><b>_IOLBF</b></dt> 
<dd>line buffered</dd> 
<dt><b>_IOFBF</b></dt> 
<dd>fully buffered</dd>
</dl> <p>Except for unbuffered files, the <i>buf</i> argument should point to a buffer at least <i>size</i> bytes long; this buffer will be used instead of the current buffer. If the argument <i>buf</i> is NULL, only the mode is affected; a new buffer will be allocated on the next read or write operation. The <b>setvbuf</b>() function may be used only after opening a stream and before any other operations have been performed on it.</p>
<p>The other three calls are, in effect, simply aliases for calls to <b>setvbuf</b>(). The <b>setbuf</b>() function is exactly equivalent to the call</p>
<p> <br/> setvbuf(stream, buf, buf ? _IOFBF : _IONBF, BUFSIZ); <br/>
</p>
<p>The <b>setbuffer</b>() function is the same, except that the size of the buffer is up to the caller, rather than being determined by the default <b>BUFSIZ</b>. The <b>setlinebuf</b>() function is exactly equivalent to the call:</p>
<p> <br/> setvbuf(stream, NULL, _IOLBF, 0); <br/>
</p> <h2>RETURN VALUE</h2>
<p>The function <b>setvbuf</b>() returns 0 on success. It returns nonzero on failure (<i>mode</i> is invalid or the request cannot be honored). It may set <i>errno</i> on failure.</p>
<p>The other functions do not return a value.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>setbuf (), setbuffer (), setlinebuf (), setvbuf ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>setbuf</b>()</dt> 
 
<dt><b>setvbuf</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>setbuf</b>()</dt> 
 
<dt><b>setvbuf</b>()</dt> 
<dd>C89, POSIX.1-2001.</dd>
</dl> <h2>CAVEATS</h2>
<p>POSIX notes that the value of <i>errno</i> is unspecified after a call to <b>setbuf</b>() and further notes that, since the value of <i>errno</i> is not required to be unchanged after a successful call to <b>setbuf</b>(), applications should instead use <b>setvbuf</b>() in order to detect errors.</p> <h2>BUGS</h2>
<p>You must make sure that the space that <i>buf</i> points to still exists by the time <i>stream</i> is closed, which also happens at program termination. For example, the following is invalid:</p>

<pre>#include &lt;stdio.h&gt;
int
main(void)
{
    char buf[BUFSIZ];
    setbuf(stdout, buf);
    printf(&quot;Hello, world!\n&quot;);
    return 0;
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-stdbuf/">stdbuf</a></b>(1), <b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3), <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-fread/">fread</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/3-puts/">puts</a></b>(3)</p>
