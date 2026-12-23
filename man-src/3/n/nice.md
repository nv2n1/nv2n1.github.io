---
title: "nice(3)"
name: "nice"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nice/"
description: "nice – change the nice value of a process"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>nice – change the nice value of a process</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int nice(int incr);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>nice</i>() function shall add the value of <i>incr</i> to the nice value of the calling process. A nice value of a process is a non-negative number for which a more positive value shall result in less favorable scheduling.</p>
<p>A maximum nice value of 2*{NZERO}-1 and a minimum nice value of 0 shall be imposed by the system. Requests for values above or below these limits shall result in the nice value being set to the corresponding limit. Only a process with appropriate privileges can lower the nice value.</p>
<p>Calling the <i>nice</i>() function has no effect on the priority of processes or threads with policy SCHED_FIFO or SCHED_RR. The effect on processes or threads with other scheduling policies is implementation-defined.</p>
<p>The nice value set with <i>nice</i>() shall be applied to the process. If the process is multi-threaded, the nice value shall affect all system scope threads in the process.</p>
<p>As -1 is a permissible return value in a successful situation, an application wishing to check for error situations should set <i>errno</i> to 0, then call <i>nice</i>(), and if it returns -1, check to see whether <i>errno</i> is non-zero.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>nice</i>() shall return the new nice value -{NZERO}. Otherwise, -1 shall be returned, the nice value of the process shall not be changed, and <i>errno</i> shall be set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>nice</i>() function shall fail if:</p>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>The <i>incr</i> argument is negative and the calling process does not have appropriate privileges.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Changing the Nice Value</h3>
<p>The following example adds the value of the <i>incr</i> argument, -20, to the nice value of the calling process.</p>
 <pre>#include &lt;unistd.h&gt;
...
int incr = -20;
int ret;</pre>
<pre>ret = nice(incr);</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>exec</i></i>, <i><i>getpriority</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;limits.h&gt;</b></i>, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
