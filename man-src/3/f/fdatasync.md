---
title: "fdatasync(3)"
name: "fdatasync"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fdatasync/"
description: "fdatasync – synchronize the data of a file (REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>fdatasync – synchronize the data of a file (<b>REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int fdatasync(int fildes);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>fdatasync</i>() function shall force all currently queued I/O operations associated with the file indicated by file descriptor <i>fildes</i> to the synchronized I/O completion state.</p>
<p>The functionality shall be equivalent to <i>fsync</i>() with the symbol _POSIX_SYNCHRONIZED_IO defined, with the exception that all I/O operations shall be completed as defined for synchronized I/O data integrity completion.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <i>fdatasync</i>() function shall return the value 0; otherwise, the function shall return the value -1 and set <i>errno</i> to indicate the error. If the <i>fdatasync</i>() function fails, outstanding I/O operations are not guaranteed to have been completed.</p> <h2>ERRORS</h2>
<p>The <i>fdatasync</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fildes</i> argument is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>This implementation does not support synchronized I/O for this file.</dd>
</dl>
<p>In the event that any of the queued I/O operations fail, <i>fdatasync</i>() shall return the error conditions defined for <i>read</i>() and <i>write</i>().</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Note that even if the file descriptor is not open for writing, if there are any pending write requests on the underlying file, then that I/O will be completed prior to the return of <i>fdatasync</i>().</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>aio_fsync</i>()</i>, <i><i>fcntl</i>()</i>, <i><i>fsync</i>()</i>, <i><i>open</i>()</i>, <i><i>read</i>()</i>, <i><i>write</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
