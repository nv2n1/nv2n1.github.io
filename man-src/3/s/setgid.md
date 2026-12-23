---
title: "setgid(3)"
name: "setgid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setgid/"
description: "setgid – set-group-ID"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>setgid – set-group-ID</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int setgid(gid_t gid);</code></pre><h2>DESCRIPTION</h2>
<p>If the process has appropriate privileges, <i>setgid</i>() shall set the real group ID, effective group ID, and the saved set-group-ID of the calling process to <i>gid</i>.</p>
<p>If the process does not have appropriate privileges, but <i>gid</i> is equal to the real group ID or the saved set-group-ID, <i>setgid</i>() shall set the effective group ID to <i>gid</i>; the real group ID and saved set-group-ID shall remain unchanged.</p>
<p>The <i>setgid</i>() function shall not affect the supplementary group list in any way.</p>
<p>Any supplementary group IDs of the calling process shall remain unchanged.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, 0 is returned. Otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>setgid</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the <i>gid</i> argument is invalid and is not supported by the implementation.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The process does not have appropriate privileges and <i>gid</i> does not match the real group ID or the saved set-group-ID.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>Refer to the RATIONALE section in <i><i>setuid</i>()</i>.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>exec</i></i>, <i><i>getegid</i>()</i>, <i><i>geteuid</i>()</i>, <i><i>getgid</i>()</i>, <i><i>getuid</i>()</i>, <i><i>setegid</i>()</i>, <i><i>seteuid</i>()</i>, <i><i>setregid</i>()</i>, <i><i>setreuid</i>()</i>, <i><i>setuid</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
