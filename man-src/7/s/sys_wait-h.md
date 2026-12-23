---
title: "sys_wait.h(7)"
name: "sys_wait-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_wait-h/"
description: "sys/wait.h – declarations for waiting"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/wait.h – declarations for waiting</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/wait.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/wait.h&gt;</i> header shall define the following symbolic constants for use with <i>waitpid</i>():</p>
<dl> 
<dt>WCONTINUED</dt> 
<dd>Report status of continued child process.</dd> 
<dt>WNOHANG</dt> 
<dd>Do not hang if no status is available; return immediately.</dd> 
<dt>WUNTRACED</dt> 
<dd>Report status of stopped child process.</dd>
</dl>
<p>The <i>&lt;sys/wait.h&gt;</i> header shall define the following macros for analysis of process status values:</p>
<dl> 
<dt>WEXITSTATUS</dt> 
<dd>Return exit status.</dd> 
<dt>WIFCONTINUED</dt> 
<dd>True if child has been continued.</dd> 
<dt>WIFEXITED</dt> 
<dd>True if child exited normally.</dd> 
<dt>WIFSIGNALED</dt> 
<dd>True if child exited due to uncaught signal.</dd> 
<dt>WIFSTOPPED</dt> 
<dd>True if child is currently stopped.</dd> 
<dt>WSTOPSIG</dt> 
<dd>Return signal number that caused process to stop.</dd> 
<dt>WTERMSIG</dt> 
<dd>Return signal number that caused process to terminate.</dd>
</dl>
<p>The <i>&lt;sys/wait.h&gt;</i> header shall define the following symbolic constants as possible values for the <i>options</i> argument to <i>waitid</i>():</p>
<dl> 
<dt>WEXITED</dt> 
<dd>Wait for processes that have exited.</dd> 
<dt>WNOWAIT</dt> 
<dd>Keep the process whose status is returned in <i>infop</i> in a waitable state.</dd> 
<dt>WSTOPPED</dt> 
<dd>Status is returned for any child that has stopped upon receipt of a signal.</dd>
</dl>
<p>The WCONTINUED and WNOHANG constants, described above for <i>waitpid</i>(), can also be used with <i>waitid</i>().</p>
<p>The type <b>idtype_t</b> shall be defined as an enumeration type whose possible values shall include at least the following: P_ALL P_PGID P_PID</p>
<p>The <i>&lt;sys/wait.h&gt;</i> header shall define the <b>id_t</b> and <b>pid_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;sys/wait.h&gt;</i> header shall define the <b>siginfo_t</b> type and the <b>sigval</b> union as described in <i>&lt;signal.h&gt;</i>.</p>
<p>Inclusion of the <i>&lt;sys/wait.h&gt;</i> header may also make visible all symbols from <i>&lt;signal.h&gt;</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>pid_t  wait(int *);
int    waitid(idtype_t, id_t, siginfo_t *, int);
pid_t  waitpid(pid_t, int *, int);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;signal.h&gt;</b></i>, <i><b>&lt;sys_resource.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>wait</i>()</i>, <i><i>waitid</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
