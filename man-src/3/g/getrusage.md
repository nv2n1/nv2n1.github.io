---
title: "getrusage(3)"
name: "getrusage"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getrusage/"
description: "getrusage – get information about resource utilization"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>getrusage – get information about resource utilization</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/resource.h&gt;
int getrusage(int who, struct rusage *r_usage);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>getrusage</i>() function shall provide measures of the resources used by the current process or its terminated and waited-for child processes. If the value of the <i>who</i> argument is RUSAGE_SELF, information shall be returned about resources used by the current process. If the value of the <i>who</i> argument is RUSAGE_CHILDREN, information shall be returned about resources used by the terminated and waited-for children of the current process. If the child is never waited for (for example, if the parent has SA_NOCLDWAIT set or sets SIGCHLD to SIG_IGN), the resource information for the child process is discarded and not included in the resource information provided by <i>getrusage</i>().</p>
<p>The <i>r_usage</i> argument is a pointer to an object of type <b>struct rusage</b> in which the returned information is stored.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>getrusage</i>() shall return 0; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>getrusage</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the <i>who</i> argument is not valid.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Using getrusage()</h3>
<p>The following example returns information about the resources used by the current process.</p>
 <pre>#include &lt;sys/resource.h&gt;
...
int who = RUSAGE_SELF;
struct rusage usage;
int ret;</pre>
<pre>ret = getrusage(who, &amp;usage);</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>exit</i>()</i>, <i><i>sigaction</i>()</i>, <i><i>time</i>()</i>, <i><i>times</i>()</i>, <i><i>wait</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_resource.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
