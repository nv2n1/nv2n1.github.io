---
title: "__fsetlocking(3)"
name: "__fsetlocking"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__fsetlocking/"
description: "__fbufsize, __flbf, __fpending, __fpurge, __freadable, __freading, __fsetlocking, __fwritable, __fwriting, _flushlbf – interfaces to stdio FILE structure"
---

<p>__fbufsize, __flbf, __fpending, __fpurge, __freadable, __freading, __fsetlocking, __fwritable, __fwriting, _flushlbf – interfaces to stdio FILE structure</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;stdio_ext.h&gt;
size_t __fbufsize(FILE *stream);
size_t __fpending(FILE *stream);
int __flbf(FILE *stream);
int __freadable(FILE *stream);
int __fwritable(FILE *stream);
int __freading(FILE *stream);
int __fwriting(FILE *stream);
int __fsetlocking(FILE *stream, int type);
void _flushlbf(void);
void __fpurge(FILE *stream);</code></pre><h2>DESCRIPTION</h2>
<p>Solaris introduced routines to allow portable access to the internals of the <i>FILE</i> structure, and glibc also implemented these.</p>
<p>The <b>__fbufsize</b>() function returns the size of the buffer currently used by the given stream.</p>
<p>The <b>__fpending</b>() function returns the number of characters in the output buffer. For wide-oriented streams the unit is wide characters. This function is undefined on buffers in reading mode, or opened read-only.</p>
<p>The <b>__flbf</b>() function returns a nonzero value if the stream is line-buffered, and zero otherwise.</p>
<p>The <b>__freadable</b>() function returns a nonzero value if the stream allows reading, and zero otherwise.</p>
<p>The <b>__fwritable</b>() function returns a nonzero value if the stream allows writing, and zero otherwise.</p>
<p>The <b>__freading</b>() function returns a nonzero value if the stream is read-only, or if the last operation on the stream was a read operation, and zero otherwise.</p>
<p>The <b>__fwriting</b>() function returns a nonzero value if the stream is write-only (or append-only), or if the last operation on the stream was a write operation, and zero otherwise.</p>
<p>The <b>__fsetlocking</b>() function can be used to select the desired type of locking on the stream. It returns the current type. The <i>type</i> argument can take the following three values:</p>
<dl> 
<dt><b>FSETLOCKING_INTERNAL</b></dt> 
<dd>Perform implicit locking around every operation on the given stream (except for the *_unlocked ones). This is the default.</dd> 
<dt><b>FSETLOCKING_BYCALLER</b></dt> 
<dd>The caller will take care of the locking (possibly using <b><a href="/docs/linux/man/3-flockfile/">flockfile</a></b>(3) in case there is more than one thread), and the stdio routines will not do locking until the state is reset to <b>FSETLOCKING_INTERNAL</b>.</dd> 
<dt><b>FSETLOCKING_QUERY</b></dt> 
<dd>Don't change the type of locking. (Only return it.)</dd>
</dl>
<p>The <b>_flushlbf</b>() function flushes all line-buffered streams. (Presumably so that output to a terminal is forced out, say before reading keyboard input.)</p>
<p>The <b>__fpurge</b>() function discards the contents of the stream's buffer.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>__fbufsize (), __fpending (), __fpurge (), __fsetlocking ()</td> <td>Thread safety</td> <td>MT-Safe race:stream</td> </tr> <tr> <td>__flbf (), __freadable (), __freading (), __fwritable (), __fwriting (), _flushlbf ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-flockfile/">flockfile</a></b>(3), <b><a href="/docs/linux/man/3-fpurge/">fpurge</a></b>(3)</p>
