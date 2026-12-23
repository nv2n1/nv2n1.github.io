---
title: "fchdir(3)"
name: "fchdir"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fchdir/"
description: "fchdir – change working directory"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>fchdir – change working directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int fchdir(int fildes);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>fchdir</i>() function shall be equivalent to <i>chdir</i>() except that the directory that is to be the new current working directory is specified by the file descriptor <i>fildes</i>.</p>
<p>A conforming application can obtain a file descriptor for a file of type directory using <i>open</i>(), provided that the file status flags and access modes do not contain O_WRONLY or O_RDWR.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>fchdir</i>() shall return 0. Otherwise, it shall return -1 and set <i>errno</i> to indicate the error. On failure the current working directory shall remain unchanged.</p> <h2>ERRORS</h2>
<p>The <i>fchdir</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied for the directory referenced by <i>fildes</i>.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fildes</i> argument is not an open file descriptor.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>The open file descriptor <i>fildes</i> does not refer to a directory.</dd>
</dl>
<p>The <i>fchdir</i>() may fail if:</p>
<dl> 
<dt><b>EINTR</b></dt> 
<dd>A signal was caught during the execution of <i>fchdir</i>().</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>chdir</i>()</i>, <i><i>dirfd</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
