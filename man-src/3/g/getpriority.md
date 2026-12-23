---
title: "getpriority(3)"
name: "getpriority"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpriority/"
description: "getpriority, setpriority – get and set the nice value"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>getpriority, setpriority – get and set the nice value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/resource.h&gt;
int getpriority(int which, id_t who);
int setpriority(int which, id_t who, int value);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>getpriority</i>() function shall obtain the nice value of a process, process group, or user. The <i>setpriority</i>() function shall set the nice value of a process, process group, or user to <i>value</i>+{NZERO}.</p>
<p>Target processes are specified by the values of the <i>which</i> and <i>who</i> arguments. The <i>which</i> argument may be one of the following values: PRIO_PROCESS, PRIO_PGRP, or PRIO_USER, indicating that the <i>who</i> argument is to be interpreted as a process ID, a process group ID, or an effective user ID, respectively. A 0 value for the <i>who</i> argument specifies the current process, process group, or user.</p>
<p>The nice value set with <i>setpriority</i>() shall be applied to the process. If the process is multi-threaded, the nice value shall affect all system scope threads in the process.</p>
<p>If more than one process is specified, <i>getpriority</i>() shall return value {NZERO} less than the lowest nice value pertaining to any of the specified processes, and <i>setpriority</i>() shall set the nice values of all of the specified processes to <i>value</i>+{NZERO}.</p>
<p>The default nice value is {NZERO}; lower nice values shall cause more favorable scheduling. While the range of valid nice values is [0,{NZERO}*2-1], implementations may enforce more restrictive limits. If <i>value</i>+{NZERO} is less than the system's lowest supported nice value, <i>setpriority</i>() shall set the nice value to the lowest supported value; if <i>value</i>+{NZERO} is greater than the system's highest supported nice value, <i>setpriority</i>() shall set the nice value to the highest supported value.</p>
<p>Only a process with appropriate privileges can lower its nice value.</p>
<p>Any processes or threads using SCHED_FIFO or SCHED_RR shall be unaffected by a call to <i>setpriority</i>(). This is not considered an error. A process which subsequently reverts to SCHED_OTHER need not have its priority affected by such a <i>setpriority</i>() call.</p>
<p>The effect of changing the nice value may vary depending on the process-scheduling algorithm in effect.</p>
<p>Since <i>getpriority</i>() can return the value -1 upon successful completion, it is necessary to set <i>errno</i> to 0 prior to a call to <i>getpriority</i>(). If <i>getpriority</i>() returns the value -1, then <i>errno</i> can be checked to see if an error occurred or if the value is a legitimate nice value.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>getpriority</i>() shall return an integer in the range -{NZERO} to {NZERO}-1. Otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p>
<p>Upon successful completion, <i>setpriority</i>() shall return 0; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error. <br/>
</p> <h2>ERRORS</h2>
<p>The <i>getpriority</i>() and <i>setpriority</i>() functions shall fail if:</p>
<dl> 
<dt><b>ESRCH</b></dt> 
<dd>No process could be located using the <i>which</i> and <i>who</i> argument values specified.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the <i>which</i> argument was not recognized, or the value of the <i>who</i> argument is not a valid process ID, process group ID, or user ID.</dd>
</dl>
<p>In addition, <i>setpriority</i>() may fail if:</p>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>A process was located, but neither the real nor effective user ID of the executing process match the effective user ID of the process whose nice value is being changed.</dd> 
<dt><b>EACCES</b></dt> 
<dd>A request was made to change the nice value to a lower numeric value and the current process does not have appropriate privileges.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Using getpriority()</h3>
<p>The following example returns the current scheduling priority for the process ID returned by the call to <i>getpid</i>().</p>
 <pre>#include &lt;sys/resource.h&gt;
...
int which = PRIO_PROCESS;
id_t pid;
int ret;</pre>
<pre>pid = getpid();
ret = getpriority(which, pid);</pre> <h3>Using setpriority()</h3>
<p>The following example sets the priority for the current process ID to -20.</p>
 <pre>#include &lt;sys/resource.h&gt;
...
int which = PRIO_PROCESS;
id_t pid;
int priority = -20;
int ret;</pre>
<pre>pid = getpid();
ret = setpriority(which, pid, priority);</pre> <h2>APPLICATION USAGE</h2>
<p>The <i>getpriority</i>() and <i>setpriority</i>() functions work with an offset nice value (nice value -{NZERO}). The nice value is in the range [0,2*{NZERO} -1], while the return value for <i>getpriority</i>() and the third parameter for <i>setpriority</i>() are in the range [-{NZERO},{NZERO} -1].</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>nice</i>()</i>, <i><i>sched_get_priority_max</i>()</i>, <i><i>sched_setscheduler</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_resource.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
