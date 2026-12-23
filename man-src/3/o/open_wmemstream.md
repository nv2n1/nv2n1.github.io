---
title: "open_wmemstream(3)"
name: "open_wmemstream"
section: "3"
letter: "o"
url: "/docs/linux/man/3-open_wmemstream/"
description: "open_memstream, open_wmemstream – open a dynamic memory buffer stream"
---

<p>open_memstream, open_wmemstream – open a dynamic memory buffer stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
FILE *open_memstream(char **ptr, size_t *sizeloc);
#include &lt;wchar.h&gt;
FILE *open_wmemstream(wchar_t **ptr, size_t *sizeloc);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>open_memstream(), open_wmemstream():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>open_memstream</b>() function opens a stream for writing to a memory buffer. The function dynamically allocates the buffer, and the buffer automatically grows as needed. Initially, the buffer has a size of zero. After closing the stream, the caller should <b><a href="/docs/linux/man/3-free/">free</a></b>(3) this buffer.</p>
<p>The locations pointed to by <i>ptr</i> and <i>sizeloc</i> are used to report, respectively, the current location and the size of the buffer. The locations referred to by these pointers are updated each time the stream is flushed (<b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3)) and when the stream is closed (<b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3)). These values remain valid only as long as the caller performs no further output on the stream. If further output is performed, then the stream must again be flushed before trying to access these values.</p>
<p>A null byte is maintained at the end of the buffer. This byte is <i>not</i> included in the size value stored at <i>sizeloc</i>.</p>
<p>The stream maintains the notion of a current position, which is initially zero (the start of the buffer). Each write operation implicitly adjusts the buffer position. The stream's buffer position can be explicitly changed with <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3) or <b><a href="/docs/linux/man/3-fseeko/">fseeko</a></b>(3). Moving the buffer position past the end of the data already written fills the intervening space with null characters.</p>
<p>The <b>open_wmemstream</b>() is similar to <b>open_memstream</b>(), but operates on wide characters instead of bytes.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>open_memstream</b>() and <b>open_wmemstream</b>() return a <i>FILE</i> pointer. Otherwise, NULL is returned and <i>errno</i> is set to indicate the error.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>open_memstream (), open_wmemstream ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>open_memstream</b>()</dt> 
<dd>glibc 1.0.x.</dd> 
<dt><b>open_wmemstream</b>()</dt> 
<dd>glibc 2.4.</dd>
</dl> <h2>NOTES</h2>
<p>There is no file descriptor associated with the file stream returned by these functions (i.e., <b><a href="/docs/linux/man/3-fileno/">fileno</a></b>(3) will return an error if called on the returned stream).</p> <h2>BUGS</h2>
<p>Before glibc 2.7, seeking past the end of a stream created by <b>open_memstream</b>() does not enlarge the buffer; instead the <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3) call fails, returning -1.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-fmemopen/">fmemopen</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fmemopen/">fmemopen</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-setbuf/">setbuf</a></b>(3)</p>
