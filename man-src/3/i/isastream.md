---
title: "isastream(3)"
name: "isastream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isastream/"
description: "isastream – test a file descriptor (STREAMS)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>isastream – test a file descriptor (<b>STREAMS</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stropts.h&gt;
int isastream(int fildes);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>isastream</i>() function shall test whether <i>fildes</i>, an open file descriptor, is associated with a STREAMS-based file.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>isastream</i>() shall return 1 if <i>fildes</i> refers to a STREAMS-based file and 0 if not. Otherwise, <i>isastream</i>() shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>isastream</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fildes</i> argument is not a valid open file descriptor.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>isastream</i>() function may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;stropts.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
