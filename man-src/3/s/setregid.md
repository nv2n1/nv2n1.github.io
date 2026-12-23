---
title: "setregid(3)"
name: "setregid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setregid/"
description: "setregid – set real and effective group IDs"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>setregid – set real and effective group IDs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int setregid(gid_t rgid, gid_t egid);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>setregid</i>() function shall set the real and effective group IDs of the calling process.</p>
<p>If <i>rgid</i> is -1, the real group ID shall not be changed; if <i>egid</i> is -1, the effective group ID shall not be changed.</p>
<p>The real and effective group IDs may be set to different values in the same call.</p>
<p>Only a process with appropriate privileges can set the real group ID and the effective group ID to any valid value.</p>
<p>A non-privileged process can set either the real group ID to the saved set-group-ID from one of the <i>exec</i> family of functions, or the effective group ID to the saved set-group-ID or the real group ID.</p>
<p>If the real group ID is being set (<i>rgid</i> is not -1), or the effective group ID is being set to a value not equal to the real group ID, then the saved set-group-ID of the current process shall be set equal to the new effective group ID.</p>
<p>Any supplementary group IDs of the calling process remain unchanged.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, 0 shall be returned. Otherwise, -1 shall be returned and <i>errno</i> set to indicate the error, and neither of the group IDs are changed.</p> <h2>ERRORS</h2>
<p>The <i>setregid</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the <i>rgid</i> or <i>egid</i> argument is invalid or out-of-range.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The process does not have appropriate privileges and a change other than changing the real group ID to the saved set-group-ID, or changing the effective group ID to the real group ID or the saved set-group-ID, was requested.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>If a non-privileged set-group-ID process sets its effective group ID to its real group ID, it can only set its effective group ID back to the previous value if <i>rgid</i> was -1 in the <i>setregid</i>() call, since the saved-group-ID is not changed in that case. If <i>rgid</i> was equal to the real group ID in the <i>setregid</i>() call, then the saved set-group-ID will also have been changed to the real user ID.</p> <h2>RATIONALE</h2>
<p>Earlier versions of this standard did not specify whether the saved set-group-ID was affected by <i>setregid</i>() calls. This version specifies common existing practice that constitutes an important security feature. The ability to set both the effective group ID and saved set-group-ID to be the same as the real group ID means that any security weakness in code that is executed after that point cannot result in malicious code being executed with the previous effective group ID. Privileged applications could already do this using just <i>setgid</i>(), but for non-privileged applications the only standard method available is to use this feature of <i>setregid</i>().</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>exec</i></i>, <i><i>getegid</i>()</i>, <i><i>geteuid</i>()</i>, <i><i>getgid</i>()</i>, <i><i>getuid</i>()</i>, <i><i>setegid</i>()</i>, <i><i>seteuid</i>()</i>, <i><i>setgid</i>()</i>, <i><i>setreuid</i>()</i>, <i><i>setuid</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
