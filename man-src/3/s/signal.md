---
title: "signal(3)"
name: "signal"
section: "3"
letter: "s"
url: "/docs/linux/man/3-signal/"
description: "signal – signal management"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>signal – signal management</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
void (*signal(int sig, void (*func)(int)))(int);</code></pre><h2>DESCRIPTION</h2>
<p>The functionality described on this reference page is aligned with the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>The <i>signal</i>() function chooses one of three ways in which receipt of the signal number <i>sig</i> is to be subsequently handled. If the value of <i>func</i> is SIG_DFL, default handling for that signal shall occur. If the value of <i>func</i> is SIG_IGN, the signal shall be ignored. Otherwise, the application shall ensure that <i>func</i> points to a function to be called when that signal occurs. An invocation of such a function because of a signal, or (recursively) of any further functions called by that invocation (other than functions in the standard library), is called a ``signal handler''.</p>
<p>When a signal occurs, and <i>func</i> points to a function, it is implementation-defined whether the equivalent of a:</p>
 <pre>signal(<i>sig</i>, SIG_DFL);</pre> <p>is executed or the implementation prevents some implementation-defined set of signals (at least including <i>sig</i>) from occurring until the current signal handling has completed. (If the value of <i>sig</i> is SIGILL, the implementation may alternatively define that no action is taken.) Next the equivalent of:</p>
 <pre>(*func)(sig);</pre> <p>is executed. If and when the function returns, if the value of <i>sig</i> was SIGFPE, SIGILL, or SIGSEGV or any other implementation-defined value corresponding to a computational exception, the behavior is undefined. Otherwise, the program shall resume execution at the point it was interrupted. The ISO C standard places a restriction on applications relating to the use of <i>raise</i>() from signal handlers. This restriction does not apply to POSIX applications, as POSIX.1‐2008 requires <i>raise</i>() to be async-signal-safe (see <i>Section 2.4.3</i>, <i>Signal Actions</i>).</p>
<p>If the process is multi-threaded, or if the process is single-threaded and a signal handler is executed other than as the result of:</p>
<dl> 
<dt> *</dt> 
<dd>The process calling <i>abort</i>(), <i>raise</i>(), <i>kill</i>(), <i>pthread_kill</i>(), or <i>sigqueue</i>() to generate a signal that is not blocked</dd> 
<dt> *</dt> 
<dd>A pending signal being unblocked and being delivered before the call that unblocked it returns</dd>
</dl>
<p>the behavior is undefined if the signal handler refers to any object other than <i>errno</i> with static storage duration other than by assigning a value to an object declared as <b>volatile sig_atomic_t</b>, or if the signal handler calls any function defined in this standard other than one of the functions listed in <i>Section 2.4</i>, <i>Signal Concepts</i>.</p>
<p>At program start-up, the equivalent of:</p>
 <pre>signal(<i>sig</i>, SIG_IGN);</pre> <p>is executed for some signals, and the equivalent of:</p>
 <pre>signal(<i>sig</i>, SIG_DFL);</pre> <p>is executed for all other signals (see <i>exec</i>).</p>
<p>The <i>signal</i>() function shall not change the setting of <i>errno</i> if successful.</p> <h2>RETURN VALUE</h2>
<p>If the request can be honored, <i>signal</i>() shall return the value of <i>func</i> for the most recent call to <i>signal</i>() for the specified signal <i>sig</i>. Otherwise, SIG_ERR shall be returned and a positive value shall be stored in <i>errno</i>.</p> <h2>ERRORS</h2>
<p>The <i>signal</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>sig</i> argument is not a valid signal number or an attempt is made to catch a signal that cannot be caught or ignore a signal that cannot be ignored.</dd>
</dl>
<p>The <i>signal</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An attempt was made to set the action to SIG_DFL for a signal that cannot be caught or ignored (or both).</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The <i>sigaction</i>() function provides a more comprehensive and reliable mechanism for controlling signals; new applications should use <i>sigaction</i>() rather than <i>signal</i>().</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.4</i>, <i>Signal Concepts</i>, <i><i>exec</i></i>, <i><i>pause</i>()</i>, <i><i>raise</i>()</i>, <i><i>sigaction</i>()</i>, <i><i>sigsuspend</i>()</i>, <i><i>waitid</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;signal.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
