---
title: "timer_delete(3)"
name: "timer_delete"
section: "3"
letter: "t"
url: "/docs/linux/man/3-timer_delete/"
description: "timer_delete – delete a per-process timer"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>timer_delete – delete a per-process timer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
int timer_delete(timer_t timerid);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>timer_delete</i>() function deletes the specified timer, <i>timerid</i>, previously created by the <i>timer_create</i>() function. If the timer is armed when <i>timer_delete</i>() is called, the behavior shall be as if the timer is automatically disarmed before removal. The disposition of pending signals for the deleted timer is unspecified.</p>
<p>The behavior is undefined if the value specified by the <i>timerid</i> argument to <i>timer_delete</i>() does not correspond to a timer ID returned by <i>timer_create</i>() but not yet deleted by <i>timer_delete</i>().</p> <h2>RETURN VALUE</h2>
<p>If successful, the <i>timer_delete</i>() function shall return a value of zero. Otherwise, the function shall return a value of -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>If an implementation detects that the value specified by the <i>timerid</i> argument to <i>timer_delete</i>() does not correspond to a timer ID returned by <i>timer_create</i>() but not yet deleted by <i>timer_delete</i>(), it is recommended that the function should fail and report an <b>[EINVAL]</b> error.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>timer_create</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;time.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
