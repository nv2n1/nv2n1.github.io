---
title: "getegid(3)"
name: "getegid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getegid/"
description: "getegid – get the effective group ID"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>getegid – get the effective group ID</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
gid_t getegid(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>getegid</i>() function shall return the effective group ID of the calling process. The <i>getegid</i>() function shall not modify <i>errno</i>.</p> <h2>RETURN VALUE</h2>
<p>The <i>getegid</i>() function shall always be successful and no return value is reserved to indicate an error.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>In a conforming environment, <i>getegid</i>() will always succeed. It is possible for implementations to provide an extension where a process in a non-conforming environment will not be associated with a user or group ID. It is recommended that such implementations return (<b>gid_t</b>)-1 and set <i>errno</i> to indicate such an environment; doing so does not violate this standard, since such an environment is already an extension.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>geteuid</i>()</i>, <i><i>getgid</i>()</i>, <i><i>getuid</i>()</i>, <i><i>setegid</i>()</i>, <i><i>seteuid</i>()</i>, <i><i>setgid</i>()</i>, <i><i>setregid</i>()</i>, <i><i>setreuid</i>()</i>, <i><i>setuid</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
