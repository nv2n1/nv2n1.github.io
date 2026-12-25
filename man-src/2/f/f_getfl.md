---
title: "F_GETFL(2)"
name: "f_getfl"
section: "2"
letter: "f"
url: "/docs/linux/man/2-f_getfl/"
description: "F_GETFL, F_SETFL – get/set file status flags"
---

<p>F_GETFL, F_SETFL – get/set file status flags</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
int fcntl(int fd, F_GETFL);
int fcntl(int fd, F_SETFL, int arg);</code></pre><h2>DESCRIPTION</h2>
<p>Each open file description has certain associated status flags, initialized by <b><a href="/docs/linux/man/2-open/">open</a></b>(2) and possibly modified by <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2). Duplicated file descriptors (made with <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2), <b><a href="/docs/linux/man/2-f_dupfd/">F_DUPFD</a></b>(2const), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), etc.) refer to the same open file description, and thus share the same file status flags.</p>
<p>The file status flags and their semantics are described in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</p>
<dl> 
<dt><b>F_GETFL</b></dt> 
<dd>Return (as the function result) the file access mode and the file status flags; <i>arg</i> is ignored.</dd> 
<dt><b>F_SETFL</b></dt> 
<dd>Set the file status flags to the value specified by <i>arg</i>. File access mode (<b>O_RDONLY</b>, <b>O_WRONLY</b>, <b>O_RDWR</b>) and file creation flags (i.e., <b>O_CREAT</b>, <b>O_EXCL</b>, <b>O_NOCTTY</b>, <b>O_TRUNC</b>) in <i>arg</i> are ignored. On Linux, this operation can change only the <b>O_APPEND</b>, <b>O_ASYNC</b>, <b>O_DIRECT</b>, <b>O_NOATIME</b>, and <b>O_NONBLOCK</b> flags. It is not possible to change the <b>O_DSYNC</b> and <b>O_SYNC</b> flags; see BUGS, below.</dd>
</dl> <h2>RETURN VALUE</h2>
<dl> 
<dt><b>F_GETFL</b></dt> 
<dd>Value of file status flags.</dd> 
<dt><b>F_SETFL</b></dt> 
<dd>Zero.</dd>
</dl>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</p>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>Attempted to clear the <b>O_APPEND</b> flag on a file that has the append-only attribute set.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>SVr4, 4.3BSD, POSIX.1-1988.</p> <h2>BUGS</h2> <h3>F_SETFL</h3>
<p>It is not possible to use <b>F_SETFL</b> to change the state of the <b>O_DSYNC</b> and <b>O_SYNC</b> flags. Attempts to change the state of these flags are silently ignored.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2)</p>
