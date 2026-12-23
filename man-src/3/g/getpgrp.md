---
title: "getpgrp(3)"
name: "getpgrp"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpgrp/"
description: "getpgrp – get the process group ID of the calling process"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>getpgrp – get the process group ID of the calling process</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
pid_t getpgrp(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>getpgrp</i>() function shall return the process group ID of the calling process.</p> <h2>RETURN VALUE</h2>
<p>The <i>getpgrp</i>() function shall always be successful and no return value is reserved to indicate an error.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>4.3 BSD provides a <i>getpgrp</i>() function that returns the process group ID for a specified process. Although this function supports job control, all known job control shells always specify the calling process with this function. Thus, the simpler System V <i>getpgrp</i>() suffices, and the added complexity of the 4.3 BSD <i>getpgrp</i>() is provided by the XSI extension <i>getpgid</i>().</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>exec</i></i>, <i><i>fork</i>()</i>, <i><i>getpgid</i>()</i>, <i><i>getpid</i>()</i>, <i><i>getppid</i>()</i>, <i><i>kill</i>()</i>, <i><i>setpgid</i>()</i>, <i><i>setsid</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
