---
title: "sched_setscheduler(3)"
name: "sched_setscheduler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sched_setscheduler/"
description: "sched_setscheduler – set scheduling policy and parameters (REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sched_setscheduler – set scheduling policy and parameters (<b>REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sched.h&gt;
int sched_setscheduler(pid_t pid, int policy,
    const struct sched_param *param);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sched_setscheduler</i>() function shall set the scheduling policy and scheduling parameters of the process specified by <i>pid</i> to <i>policy</i> and the parameters specified in the <b>sched_param</b> structure pointed to by <i>param</i>, respectively. The value of the <i>sched_priority</i> member in the <b>sched_param</b> structure shall be any integer within the inclusive priority range for the scheduling policy specified by <i>policy</i>. If the value of <i>pid</i> is negative, the behavior of the <i>sched_setscheduler</i>() function is unspecified.</p>
<p>The possible values for the <i>policy</i> parameter are defined in the <i>&lt;sched.h&gt;</i> header.</p>
<p>If a process specified by <i>pid</i> exists, and if the calling process has permission, the scheduling policy and scheduling parameters shall be set for the process whose process ID is equal to <i>pid</i>.</p>
<p>If <i>pid</i> is zero, the scheduling policy and scheduling parameters shall be set for the calling process.</p>
<p>The conditions under which one process has appropriate privileges to change the scheduling parameters of another process are implementation-defined.</p>
<p>Implementations may require that the requesting process have permission to set its own scheduling parameters or those of another process. Additionally, implementation-defined restrictions may apply as to the appropriate privileges required to set the scheduling policy of the process, or the scheduling policy of another process, to a particular value.</p>
<p>The <i>sched_setscheduler</i>() function shall be considered successful if it succeeds in setting the scheduling policy and scheduling parameters of the process specified by <i>pid</i> to the values specified by <i>policy</i> and the structure pointed to by <i>param</i>, respectively.</p>
<p>See <i>Scheduling Policies</i> for a description on how this function affects the scheduling of the threads within the target process.</p>
<p>If the current scheduling policy for the target process is not SCHED_FIFO, SCHED_RR, or SCHED_SPORADIC, the result is implementation-defined; this case includes the SCHED_OTHER policy.</p>
<p>The specified <i>sched_ss_repl_period</i> shall be greater than or equal to the specified <i>sched_ss_init_budget</i> for the function to succeed; if it is not, then the function shall fail.</p>
<p>The value of <i>sched_ss_max_repl</i> shall be within the inclusive range [1,{SS_REPL_MAX}] for the function to succeed; if not, the function shall fail. It is unspecified whether the <i>sched_ss_repl_period</i> and <i>sched_ss_init_budget</i> values are stored as provided by this function or are rounded to align with the resolution of the clock being used.</p>
<p>This function is not atomic with respect to other threads in the process. Threads may continue to execute while this function call is in the process of changing the scheduling policy and associated scheduling parameters for the underlying kernel-scheduled entities used by the process contention scope threads.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the function shall return the former scheduling policy of the specified process. If the <i>sched_setscheduler</i>() function fails to complete successfully, the policy and scheduling parameters shall remain unchanged, and the function shall return a value of -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>sched_setscheduler</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the <i>policy</i> parameter is invalid, or one or more of the parameters contained in <i>param</i> is outside the valid range for the specified scheduling policy.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The requesting process does not have permission to set either or both of the scheduling parameters or the scheduling policy of the specified process.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No process can be found corresponding to that specified by <i>pid</i>.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Scheduling Policies</i>, <i><i>sched_getparam</i>()</i>, <i><i>sched_getscheduler</i>()</i>, <i><i>sched_setparam</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sched.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
