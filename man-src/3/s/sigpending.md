---
title: "sigpending(3)"
name: "sigpending"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sigpending/"
description: "sigpending – examine pending signals"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sigpending – examine pending signals</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int sigpending(sigset_t *set);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sigpending</i>() function shall store, in the location referenced by the <i>set</i> argument, the set of signals that are blocked from delivery to the calling thread and that are pending on the process or the calling thread.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>sigpending</i>() shall return 0; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>exec</i></i>, <i><i>pthread_sigmask</i>()</i>, <i><i>sigaddset</i>()</i>, <i><i>sigdelset</i>()</i>, <i><i>sigemptyset</i>()</i>, <i><i>sigfillset</i>()</i>, <i><i>sigismember</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;signal.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
