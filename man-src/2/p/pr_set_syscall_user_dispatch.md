---
title: "PR_SET_SYSCALL_USER_DISPATCH(2)"
name: "pr_set_syscall_user_dispatch"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_syscall_user_dispatch/"
description: "PR_SET_SYSCALL_USER_DISPATCH – set the system-call user dispatch mechanism for the calling thread"
---

<p>PR_SET_SYSCALL_USER_DISPATCH – set the system-call user dispatch mechanism for the calling thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_SYSCALL_USER_DISPATCH, long op, ...);
int prctl(PR_SET_SYSCALL_USER_DISPATCH, PR_SYS_DISPATCH_ON,
          unsigned long off, unsigned long size, int8_t *switch);
int prctl(PR_SET_SYSCALL_USER_DISPATCH, PR_SYS_DISPATCH_OFF, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Configure the Syscall User Dispatch mechanism for the calling thread. This mechanism allows an application to selectively intercept system calls so that they can be handled within the application itself. Interception takes the form of a thread-directed <b>SIGSYS</b> signal that is delivered to the thread when it makes a system call. If intercepted, the system call is not executed by the kernel.</p>
<dl> 
<dt><b>PR_SYS_DISPATCH_ON</b></dt> 
<dd>Enable this mechanism.</dd>
<dd>Once enabled, further system calls will be selectively intercepted, depending on a control variable provided by user space. In this case, <i>off</i> and <i>size</i> respectively identify the offset and size of a single contiguous memory region in the process address space from where system calls are always allowed to be executed, regardless of the control variable. (Typically, this area would include the area of memory containing the C library.)</dd> 
 
<dd><i>switch</i> points to a variable that is a fast switch to allow/block system call execution without the overhead of doing another system call to re-configure Syscall User Dispatch. This control variable can either be set to <b>SYSCALL_DISPATCH_FILTER_BLOCK</b> to block system calls from executing or to <b>SYSCALL_DISPATCH_FILTER_ALLOW</b> to temporarily allow them to be executed. This value is checked by the kernel on every system call entry, and any unexpected value will raise an uncatchable <b>SIGSYS</b> at that time, killing the application.</dd> 
 
<dd>When a system call is intercepted, the kernel sends a thread-directed <b>SIGSYS</b> signal to the triggering thread. Various fields will be set in the <i>siginfo_t</i> structure (see <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)) associated with the signal:</dd></dl> <dl> 
<dt>•</dt> 
<dd><i>si_signo</i> will contain <b>SIGSYS</b>.</dd> 
<dt>•</dt> 
<dd><i>si_call_addr</i> will show the address of the system call instruction.</dd> 
<dt>•</dt> 
<dd><i>si_syscall</i> and <i>si_arch</i> will indicate which system call was attempted.</dd> 
<dt>•</dt> 
<dd><i>si_code</i> will contain <b>SYS_USER_DISPATCH</b>.</dd> 
<dt>•</dt> 
<dd><i>si_errno</i> will be set to 0.</dd>
<dd>The program counter will be as though the system call happened (i.e., the program counter will not point to the system call instruction).</dd> 
 
<dd>When the signal handler returns to the kernel, the system call completes immediately and returns to the calling thread, without actually being executed. If necessary (i.e., when emulating the system call on user space.), the signal handler should set the system call return value to a sane value, by modifying the register context stored in the <i>ucontext</i> argument of the signal handler. See <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigreturn/">sigreturn</a></b>(2), and <b><a href="/docs/linux/man/3-getcontext/">getcontext</a></b>(3) for more information.</dd></dl>
<dl> 
<dt><b>PR_SYS_DISPATCH_OFF</b></dt> 
<dd>Syscall User Dispatch is disabled for that thread.</dd>
</dl>
<p>The setting is not preserved across <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), or <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>switch</i> is an invalid address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>op</i> is <b>PR_SYS_DISPATCH_ON</b> and the memory range specified is outside the address space of the process.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>op</i> is invalid.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux. x86 only.</p> <h2>HISTORY</h2>
<p>Linux 5.11 (x86).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)</p>
<p>For more information, see the kernel source file <i>Documentation/admin-guide/syscall-user-dispatch.rst</i></p>
