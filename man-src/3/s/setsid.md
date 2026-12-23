---
title: "setsid(3)"
name: "setsid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setsid/"
description: "setsid – create session and set process group ID"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>setsid – create session and set process group ID</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
pid_t setsid(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>setsid</i>() function shall create a new session, if the calling process is not a process group leader. Upon return the calling process shall be the session leader of this new session, shall be the process group leader of a new process group, and shall have no controlling terminal. The process group ID of the calling process shall be set equal to the process ID of the calling process. The calling process shall be the only process in the new process group and the only process in the new session.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>setsid</i>() shall return the value of the new process group ID of the calling process. Otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>setsid</i>() function shall fail if:</p>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>The calling process is already a process group leader, or the process group ID of a process other than the calling process matches the process ID of the calling process.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>setsid</i>() function is similar to the <i>setpgrp</i>() function of System V. System V, without job control, groups processes into process groups and creates new process groups via <i>setpgrp</i>(); only one process group may be part of a login session.</p>
<p>Job control allows multiple process groups within a login session. In order to limit job control actions so that they can only affect processes in the same login session, this volume of POSIX.1‐2017 adds the concept of a session that is created via <i>setsid</i>(). The <i>setsid</i>() function also creates the initial process group contained in the session. Additional process groups can be created via the <i>setpgid</i>() function. A System V process group would correspond to a POSIX System Interfaces session containing a single POSIX process group. Note that this function requires that the calling process not be a process group leader. The usual way to ensure this is true is to create a new process with <i>fork</i>() and have it call <i>setsid</i>(). The <i>fork</i>() function guarantees that the process ID of the new process does not match any existing process group ID.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>getsid</i>()</i>, <i><i>setpgid</i>()</i>, <i><i>setpgrp</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
