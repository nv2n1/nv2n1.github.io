---
title: "pause(3)"
name: "pause"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pause/"
description: "pause – suspend the thread until a signal is received"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pause – suspend the thread until a signal is received</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int pause(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pause</i>() function shall suspend the calling thread until delivery of a signal whose action is either to execute a signal-catching function or to terminate the process.</p>
<p>If the action is to terminate the process, <i>pause</i>() shall not return.</p>
<p>If the action is to execute a signal-catching function, <i>pause</i>() shall return after the signal-catching function returns.</p> <h2>RETURN VALUE</h2>
<p>Since <i>pause</i>() suspends thread execution indefinitely unless interrupted by a signal, there is no successful completion return value. A value of -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>pause</i>() function shall fail if:</p>
<dl> 
<dt><b>EINTR</b></dt> 
<dd>A signal is caught by the calling process and control is returned from the signal-catching function.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Many common uses of <i>pause</i>() have timing windows. The scenario involves checking a condition related to a signal and, if the signal has not occurred, calling <i>pause</i>(). When the signal occurs between the check and the call to <i>pause</i>(), the process often blocks indefinitely. The <i>sigprocmask</i>() and <i>sigsuspend</i>() functions can be used to avoid this type of problem.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>sigsuspend</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
