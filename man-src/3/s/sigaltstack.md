---
title: "sigaltstack(3)"
name: "sigaltstack"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sigaltstack/"
description: "sigaltstack – set and get signal alternate stack context"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sigaltstack – set and get signal alternate stack context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int sigaltstack(const stack_t *restrict ss, stack_t *restrict oss);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sigaltstack</i>() function allows a process to define and examine the state of an alternate stack for signal handlers for the current thread. Signals that have been explicitly declared to execute on the alternate stack shall be delivered on the alternate stack.</p>
<p>If <i>ss</i> is not a null pointer, it points to a <b>stack_t</b> structure that specifies the alternate signal stack that shall take effect upon return from <i>sigaltstack</i>(). The <i>ss_flags</i> member specifies the new stack state. If it is set to SS_DISABLE, the stack is disabled and <i>ss_sp</i> and <i>ss_size</i> are ignored. Otherwise, the stack shall be enabled, and the <i>ss_sp</i> and <i>ss_size</i> members specify the new address and size of the stack.</p>
<p>The range of addresses starting at <i>ss_sp</i> up to but not including <i>ss_sp</i>+<i>ss_size</i> is available to the implementation for use as the stack. This function makes no assumptions regarding which end is the stack base and in which direction the stack grows as items are pushed.</p>
<p>If <i>oss</i> is not a null pointer, upon successful completion it shall point to a <b>stack_t</b> structure that specifies the alternate signal stack that was in effect prior to the call to <i>sigaltstack</i>(). The <i>ss_sp</i> and <i>ss_size</i> members specify the address and size of that stack. The <i>ss_flags</i> member specifies the stack's state, and may contain one of the following values:</p>
<dl> 
<dt>SS_ONSTACK</dt> 
<dd>The process is currently executing on the alternate signal stack. Attempts to modify the alternate signal stack while the process is executing on it fail. This flag shall not be modified by processes.</dd> 
<dt>SS_DISABLE</dt> 
<dd>The alternate signal stack is currently disabled.</dd>
</dl>
<p>The value SIGSTKSZ is a system default specifying the number of bytes that would be used to cover the usual case when manually allocating an alternate stack area. The value MINSIGSTKSZ is defined to be the minimum stack size for a signal handler. In computing an alternate stack size, a program should add that amount to its stack requirements to allow for the system implementation overhead. The constants SS_ONSTACK, SS_DISABLE, SIGSTKSZ, and MINSIGSTKSZ are defined in <i>&lt;signal.h&gt;</i>.</p>
<p>After a successful call to one of the <i>exec</i> functions, there are no alternate signal stacks in the new process image.</p>
<p>In some implementations, a signal (whether or not indicated to execute on the alternate stack) shall always execute on the alternate stack if it is delivered while another signal is being caught using the alternate stack.</p>
<p>Use of this function by library threads that are not bound to kernel-scheduled entities results in undefined behavior.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>sigaltstack</i>() shall return 0; otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>sigaltstack</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>ss</i> argument is not a null pointer, and the <i>ss_flags</i> member pointed to by <i>ss</i> contains flags other than SS_DISABLE.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The size of the alternate stack area is less than MINSIGSTKSZ.</dd> 
<dt><b>EPERM</b></dt> 
<dd>An attempt was made to modify an active stack.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Allocating Memory for an Alternate Stack</h3>
<p>The following example illustrates a method for allocating memory for an alternate stack.</p>
 <pre>#include &lt;signal.h&gt;
...
if ((sigstk.ss_sp = malloc(SIGSTKSZ)) == NULL)
    /* Error return. */
sigstk.ss_size = SIGSTKSZ;
sigstk.ss_flags = 0;
if (sigaltstack(&amp;sigstk,(stack_t *)0) &lt; 0)
    perror(&quot;sigaltstack&quot;);</pre> <h2>APPLICATION USAGE</h2>
<p>On some implementations, stack space is automatically extended as needed. On those implementations, automatic extension is typically not available for an alternate stack. If the stack overflows, the behavior is undefined.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.4</i>, <i>Signal Concepts</i>, <i><i>exec</i></i>, <i><i>sigaction</i>()</i>, <i><i>sigsetjmp</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;signal.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
