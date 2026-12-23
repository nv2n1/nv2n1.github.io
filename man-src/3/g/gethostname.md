---
title: "gethostname(3)"
name: "gethostname"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gethostname/"
description: "gethostname – get name of current host"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>gethostname – get name of current host</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int gethostname(char *name, size_t namelen);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>gethostname</i>() function shall return the standard host name for the current machine. The <i>namelen</i> argument shall specify the size of the array pointed to by the <i>name</i> argument. The returned name shall be null-terminated, except that if <i>namelen</i> is an insufficient length to hold the host name, then the returned name shall be truncated and it is unspecified whether the returned name is null-terminated.</p>
<p>Host names are limited to {HOST_NAME_MAX} bytes.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, 0 shall be returned; otherwise, -1 shall be returned.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>gethostid</i>()</i>, <i><i>uname</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
