---
title: "waitid(3)"
name: "waitid"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waitid/"
description: "waitid – wait for a child process to change state"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>waitid – wait for a child process to change state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/wait.h&gt;
int waitid(idtype_t idtype, id_t id, siginfo_t *infop, int options);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>waitid</i>() function shall obtain status information (see <i>Section 2.13</i>, <i>Status Information</i>) pertaining to termination, stop, and/or continue events in one of the caller's child processes.</p>
<p>The <i>waitid</i>() function shall cause the calling thread to become blocked until an error occurs or status information becomes available to the calling thread that satisfies all of the following properties (``matching status information''):</p>
<dl> 
<dt> *</dt> 
<dd>The status information is from one of the child processes in the set of child processes specified by the <i>idtype</i> and <i>id</i> arguments.</dd> 
<dt> *</dt> 
<dd>The state change in the status information matches one of the state change flags set in the <i>options</i> argument.</dd>
</dl>
<p>If matching status information is available prior to the call to <i>waitid</i>(), return shall be immediate. If matching status information is available for two or more child processes, the order in which their status is reported is unspecified.</p>
<p>As described in <i>Section 2.13</i>, <i>Status Information</i>, the <i>waitid</i>() function consumes the status information it obtains unless the WNOWAIT flag is set in the <i>options</i> argument.</p>
<p>The behavior when multiple threads are blocked in <i>wait</i>(), <i>waitid</i>(), or <i>waitpid</i>() is described in <i>Section 2.13</i>, <i>Status Information</i>.</p>
<p>The <i>waitid</i>() function shall record the obtained status information in the structure pointed to by <i>infop</i>. The fields of the structure pointed to by <i>infop</i> shall be filled in as described under ``Pointer to a Function'' in <i>Section 2.4.3</i>, <i>Signal Actions</i>.</p>
<p>The <i>idtype</i> and <i>id</i> arguments are used to specify which children <i>waitid</i>() waits for.</p>
<p>If <i>idtype</i> is P_PID, <i>waitid</i>() shall wait for the child with a process ID equal to (<b>pid_t</b>)<i>id</i>.</p>
<p>If <i>idtype</i> is P_PGID, <i>waitid</i>() shall wait for any child with a process group ID equal to (<b>pid_t</b>)<i>id</i>.</p>
<p>If <i>idtype</i> is P_ALL, <i>waitid</i>() shall wait for any children and <i>id</i> is ignored.</p>
<p>The <i>options</i> argument is used to specify which state changes <i>waitid</i>() shall wait for. It is formed by OR'ing together the following flags:</p>
<dl> 
<dt>WCONTINUED</dt> 
<dd>Status shall be returned for any continued child process whose status either has not been reported since it continued from a job control stop or has been reported only by calls to <i>waitid</i>() with the WNOWAIT flag set.</dd> 
<dt>WEXITED</dt> 
<dd>Wait for processes that have exited.</dd> 
<dt>WNOHANG</dt> 
<dd>Do not hang if no status is available; return immediately.</dd> 
<dt>WNOWAIT</dt> 
<dd>Keep the process whose status is returned in <i>infop</i> in a waitable state. This shall not affect the state of the process; the process may be waited for again after this call completes.</dd> 
<dt>WSTOPPED</dt> 
<dd>Status shall be returned for any child that has stopped upon receipt of a signal, and whose status either has not been reported since it stopped or has been reported only by calls to <i>waitid</i>() with the WNOWAIT flag set.</dd>
</dl>
<p>Applications shall specify at least one of the flags WEXITED, WSTOPPED, or WCONTINUED to be OR'ed in with the <i>options</i> argument.</p>
<p>The application shall ensure that the <i>infop</i> argument points to a <b>siginfo_t</b> structure. If <i>waitid</i>() returns because a child process was found that satisfied the conditions indicated by the arguments <i>idtype</i> and <i>options</i>, then the structure pointed to by <i>infop</i> shall be filled in by the system with the status of the process; the <i>si_signo</i> member shall be set equal to SIGCHLD. If <i>waitid</i>() returns because WNOHANG was specified and status is not available for any process specified by <i>idtype</i> and <i>id</i>, then the <i>si_signo</i> and <i>si_pid</i> members of the structure pointed to by <i>infop</i> shall be set to zero and the values of other members of the structure are unspecified.</p> <h2>RETURN VALUE</h2>
<p>If WNOHANG was specified and status is not available for any process specified by <i>idtype</i> and <i>id</i>, 0 shall be returned. If <i>waitid</i>() returns due to the change of state of one of its children, 0 shall be returned. Otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>waitid</i>() function shall fail if:</p>
<dl> 
<dt><b>ECHILD</b></dt> 
<dd>The calling process has no existing unwaited-for child processes.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The <i>waitid</i>() function was interrupted by a signal.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid value was specified for <i>options</i>, or <i>idtype</i> and <i>id</i> specify an invalid set of processes.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Calls to <i>waitid</i>() with <i>idtype</i> equal to P_ALL will collect information about any child process. This may result in interactions with other interfaces that may be waiting for their own children (such as by use of <i>system</i>()). For this reason it is recommended that portable applications not use <i>waitid</i>() with idtype of P_ALL. See also APPLICATION USAGE for <i>wait</i>().</p>
<p>As specified in <i>Consequences of Process Termination</i>, if the calling process has SA_NOCLDWAIT set or has SIGCHLD set to SIG_IGN, then the termination of a child process will not cause status information to become available to a thread blocked in <i>wait</i>(), <i>waitid</i>(), or <i>waitpid</i>(). Thus, a thread blocked in one of the wait functions will remain blocked unless some other condition causes the thread to resume execution (such as an <b>[ECHILD]</b> failure due to no remaining children in the set of waited-for children).</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.4.3</i>, <i>Signal Actions</i>, <i>Section 2.13</i>, <i>Status Information</i>, <i><i>exec</i></i>, <i><i>exit</i>()</i>, <i><i>wait</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;signal.h&gt;</b></i>, <i><b>&lt;sys_wait.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
