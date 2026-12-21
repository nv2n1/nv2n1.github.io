---
title: "tmpfile(3)"
name: "tmpfile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tmpfile/"
description: "tmpfile – create a temporary file"
---

<p>tmpfile – create a temporary file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
FILE *tmpfile(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tmpfile</b>() function opens a unique temporary file in binary read/write (w+b) mode. The file will be automatically deleted when it is closed or the program terminates.</p> <h2>RETURN VALUE</h2>
<p>The <b>tmpfile</b>() function returns a stream descriptor, or NULL if a unique filename cannot be generated or the unique file cannot be opened. In the latter case, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission denied for directory in file's path prefix.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>Unable to generate a unique filename.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was interrupted by a signal; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>There was no room in the directory to add the new filename.</dd> 
<dt><b>EROFS</b></dt> 
<dd>Read-only filesystem.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tmpfile ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The standard does not specify the directory that <b>tmpfile</b>() will use. glibc will try the path prefix <i>P_tmpdir</i> defined in <i>&lt;stdio.h&gt;</i>, and if that fails, then the directory <i>/tmp</i>.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD, SUSv2.</p> <h2>NOTES</h2>
<p>POSIX.1-2001 specifies: an error message may be written to <i>stdout</i> if the stream cannot be opened.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3), <b><a href="/docs/linux/man/3-mktemp/">mktemp</a></b>(3), <b><a href="/docs/linux/man/3-tempnam/">tempnam</a></b>(3), <b><a href="/docs/linux/man/3-tmpnam/">tmpnam</a></b>(3)</p>
