---
title: "setpgrp(3)"
name: "setpgrp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setpgrp/"
description: "setpgrp – set the process group ID"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>setpgrp – set the process group ID</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
pid_t setpgrp(void);</code></pre><h2>DESCRIPTION</h2>
<p>If the calling process is not already a session leader, <i>setpgrp</i>() sets the process group ID of the calling process to the process ID of the calling process. If <i>setpgrp</i>() creates a new session, then the new session has no controlling terminal.</p>
<p>The <i>setpgrp</i>() function has no effect when the calling process is a session leader.</p> <h2>RETURN VALUE</h2>
<p>Upon completion, <i>setpgrp</i>() shall return the process group ID.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>It is unspecified whether this function behaves as <i>setpgid</i>(0,0) or <i>setsid</i>() unless the process is already a session leader. Therefore, applications are encouraged to use <i>setpgid</i>() or <i>setsid</i>() as appropriate.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>setpgrp</i>() function may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>exec</i></i>, <i><i>fork</i>()</i>, <i><i>getpid</i>()</i>, <i><i>getsid</i>()</i>, <i><i>kill</i>()</i>, <i><i>setpgid</i>()</i>, <i><i>setsid</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
