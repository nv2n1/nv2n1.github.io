---

title: "fmemopen(3)"
name: "fmemopen"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fmemopen/"
description: "fmemopen – open memory as stream"
---

<p>fmemopen – open memory as stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
FILE *fmemopen(size_t size;
               void buf[size], size_t size, const char *mode);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fmemopen():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fmemopen</b>() function opens a stream that permits the access specified by <i>mode</i>. The stream allows I/O to be performed on the string or memory buffer pointed to by <i>buf</i>.</p>
<p>The <i>mode</i> argument specifies the semantics of I/O on the stream, and is one of the following:</p>
<dl> 
<dt><i>r</i></dt> 
<dd>The stream is opened for reading.</dd> 
<dt><i>w</i></dt> 
<dd>The stream is opened for writing.</dd> 
<dt><i>a</i></dt> 
<dd>Append; open the stream for writing, with the initial buffer position set to the first null byte.</dd> 
<dt><i>r+</i></dt> 
<dd>Open the stream for reading and writing.</dd> 
<dt><i>w+</i></dt> 
<dd>Open the stream for reading and writing. The buffer contents are truncated (i.e., '\0' is placed in the first byte of the buffer).</dd> 
<dt><i>a+</i></dt> 
<dd>Append; open the stream for reading and writing, with the initial buffer position set to the first null byte.</dd>
</dl>
<p>The stream maintains the notion of a current position, the location where the next I/O operation will be performed. The current position is implicitly updated by I/O operations. It can be explicitly updated using <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3), and determined using <b><a href="/docs/linux/man/3-ftell/">ftell</a></b>(3). In all modes other than append, the initial position is set to the start of the buffer. In append mode, if no null byte is found within the buffer, then the initial position is <i>size+1</i>.</p>
<p>If <i>buf</i> is specified as NULL, then <b>fmemopen</b>() allocates a buffer of <i>size</i> bytes. This is useful for an application that wants to write data to a temporary buffer and then read it back again. The initial position is set to the start of the buffer. The buffer is automatically freed when the stream is closed. Note that the caller has no way to obtain a pointer to the temporary buffer allocated by this call (but see <b>open_memstream</b>(3)).</p>
<p>If <i>buf</i> is not NULL, then it should point to a buffer of at least <i>size</i> bytes allocated by the caller.</p>
<p>When a stream that has been opened for writing is flushed (<b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3)) or closed (<b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3)), a null byte is written at the end of the buffer if there is space. The caller should ensure that an extra byte is available in the buffer (and that <i>size</i> counts that byte) to allow for this.</p>
<p>In a stream opened for reading, null bytes ('\0') in the buffer do not cause read operations to return an end-of-file indication. A read from the buffer will indicate end-of-file only when the current buffer position advances <i>size</i> bytes past the start of the buffer.</p>
<p>Write operations take place either at the current position (for modes other than append), or at the current size of the stream (for append modes).</p>
<p>Attempts to write more than <i>size</i> bytes to the buffer result in an error. By default, such errors will be visible (by the absence of data) only when the <i>stdio</i> buffer is flushed. Disabling buffering with the following call may be useful to detect errors at the time of an output operation:</p>

<pre>setbuf(stream, NULL);
</pre><h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>fmemopen</b>() returns a <i>FILE</i> pointer. Otherwise, NULL is returned and <i>errno</i> is set to indicate the error.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fmemopen (),</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 1.0.x. POSIX.1-2008.</p>
<p>POSIX.1-2008 specifies that 'b' in <i>mode</i> shall be ignored. However, Technical Corrigendum 1 adjusts the standard to allow implementation-specific treatment for this case, thus permitting the glibc treatment of 'b'.</p>
<p>With glibc 2.22, binary mode (see below) was removed, many longstanding bugs in the implementation of <b>fmemopen</b>() were fixed, and a new versioned symbol was created for this interface.</p> <h3>Binary mode</h3>
<p>From glibc 2.9 to glibc 2.21, the glibc implementation of <b>fmemopen</b>() supported a &quot;binary&quot; mode, enabled by specifying the letter 'b' as the second character in <i>mode</i>. In this mode, writes don't implicitly add a terminating null byte, and <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3) <b>SEEK_END</b> is relative to the end of the buffer (i.e., the value specified by the <i>size</i> argument), rather than the current string length.</p>
<p>An API bug afflicted the implementation of binary mode: to specify binary mode, the 'b' must be the <i>second</i> character in <i>mode</i>. Thus, for example, &quot;wb+&quot; has the desired effect, but &quot;w+b&quot; does not. This is inconsistent with the treatment of <i>mode</i> by <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3).</p>
<p>Binary mode was removed in glibc 2.22; a 'b' specified in <i>mode</i> has no effect.</p> <h2>NOTES</h2>
<p>There is no file descriptor associated with the file stream returned by this function (i.e., <b><a href="/docs/linux/man/3-fileno/">fileno</a></b>(3) will return an error if called on the returned stream).</p> <h2>BUGS</h2>
<p>Before glibc 2.22, if <i>size</i> is specified as zero, <b>fmemopen</b>() fails with the error <b>EINVAL</b>. It would be more consistent if this case successfully created a stream that then returned end-of-file on the first attempt at reading; since glibc 2.22, the glibc implementation provides that behavior.</p>
<p>Before glibc 2.22, specifying append mode (&quot;a&quot; or &quot;a+&quot;) for <b>fmemopen</b>() sets the initial buffer position to the first null byte, but (if the current position is reset to a location other than the end of the stream) does not force subsequent writes to append at the end of the stream. This bug is fixed in glibc 2.22.</p>
<p>Before glibc 2.22, if the <i>mode</i> argument to <b>fmemopen</b>() specifies append (&quot;a&quot; or &quot;a+&quot;), and the <i>size</i> argument does not cover a null byte in <i>buf</i>, then, according to POSIX.1-2008, the initial buffer position should be set to the next byte after the end of the buffer. However, in this case the glibc <b>fmemopen</b>() sets the buffer position to -1. This bug is fixed in glibc 2.22.</p>
<p>Before glibc 2.22, when a call to <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3) with a <i>whence</i> value of <b>SEEK_END</b> was performed on a stream created by <b>fmemopen</b>(), the <i>offset</i> was <i>subtracted</i> from the end-of-stream position, instead of being added. This bug is fixed in glibc 2.22.</p>
<p>The glibc 2.9 addition of &quot;binary&quot; mode for <b>fmemopen</b>() silently changed the ABI: previously, <b>fmemopen</b>() ignored 'b' in <i>mode</i>.</p> <h2>EXAMPLES</h2>
<p>The program below uses <b>fmemopen</b>() to open an input buffer, and <b>open_memstream</b>(3) to open a dynamically sized output buffer. The program scans its input string (taken from the program's first command-line argument) reading integers, and writes the squares of these integers to the output buffer. An example of the output produced by this program is the following:</p>

<pre>$<b> ./a.out '1 23 43'</b>
size=11; ptr=1 529 1849
</pre><h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
int
main(int argc, char *argv[])
{
    FILE *out, *in;
    int v, s;
    size_t size;
    char *ptr;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s '&lt;num&gt;...'\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    in = fmemopen(argv[1], strlen(argv[1]), &quot;r&quot;);
    if (in == NULL)
        err(EXIT_FAILURE, &quot;fmemopen&quot;);
    out = open_memstream(&amp;ptr, &amp;size);
    if (out == NULL)
        err(EXIT_FAILURE, &quot;open_memstream&quot;);
    for (;;) {
        s = fscanf(in, &quot;%d&quot;, &amp;v);
        if (s &lt;= 0)
            break;
        s = fprintf(out, &quot;%d &quot;, v * v);
        if (s == -1)
            err(EXIT_FAILURE, &quot;fprintf&quot;);
    }
    fclose(in);
    fclose(out);
    printf(&quot;size=%zu; ptr=%s\n&quot;, size, ptr);
    free(ptr);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-fopencookie/">fopencookie</a></b>(3), <b>open_memstream</b>(3)</p>
