---
title: "setreuid(3)"
name: "setreuid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setreuid/"
description: "setreuid – set real and effective user IDs"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>setreuid – set real and effective user IDs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int setreuid(uid_t ruid, uid_t euid);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>setreuid</i>() function shall set the real and effective user IDs of the current process to the values specified by the <i>ruid</i> and <i>euid</i> arguments. If <i>ruid</i> or <i>euid</i> is -1, the corresponding effective or real user ID of the current process shall be left unchanged.</p>
<p>A process with appropriate privileges can set either ID to any value. An unprivileged process can only set the effective user ID if the <i>euid</i> argument is equal to either the real, effective, or saved user ID of the process.</p>
<p>If the real user ID is being set (<i>ruid</i> is not -1), or the effective user ID is being set to a value not equal to the real user ID, then the saved set-user-ID of the current process shall be set equal to the new effective user ID.</p>
<p>It is unspecified whether a process without appropriate privileges is permitted to change the real user ID to match the current effective user ID or saved set-user-ID of the process.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, 0 shall be returned. Otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>setreuid</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the <i>ruid</i> or <i>euid</i> argument is invalid or out-of-range.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The current process does not have appropriate privileges, and either an attempt was made to change the effective user ID to a value other than the real user ID or the saved set-user-ID or an attempt was made to change the real user ID to a value not permitted by the implementation.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Setting the Effective User ID to the Real User ID</h3>
<p>The following example sets the effective user ID of the calling process to the real user ID, so that files created later will be owned by the current user. It also sets the saved set-user-ID to the real user ID, so any future attempt to set the effective user ID back to its previous value will fail.</p>
 <pre>#include &lt;unistd.h&gt;
#include &lt;sys/types.h&gt;
...
setreuid(getuid(), getuid());
...</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>Earlier versions of this standard did not specify whether the saved set-user-ID was affected by <i>setreuid</i>() calls. This version specifies common existing practice that constitutes an important security feature. The ability to set both the effective user ID and saved set-user-ID to be the same as the real user ID means that any security weakness in code that is executed after that point cannot result in malicious code being executed with the previous effective user ID. Privileged applications could already do this using just <i>setuid</i>(), but for non-privileged applications the only standard method available is to use this feature of <i>setreuid</i>().</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>getegid</i>()</i>, <i><i>geteuid</i>()</i>, <i><i>getgid</i>()</i>, <i><i>getuid</i>()</i>, <i><i>setegid</i>()</i>, <i><i>seteuid</i>()</i>, <i><i>setgid</i>()</i>, <i><i>setregid</i>()</i>, <i><i>setuid</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
