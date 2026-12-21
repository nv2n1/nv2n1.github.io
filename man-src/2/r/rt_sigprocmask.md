---

title: "rt_sigprocmask(2)"
name: "rt_sigprocmask"
section: "2"
letter: "r"
url: "/docs/linux/man/2-rt_sigprocmask/"
description: "sigprocmask, rt_sigprocmask – examine and change blocked signals"
---

<p>sigprocmask, rt_sigprocmask – examine and change blocked signals</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
/* Prototype for the glibc wrapper function */
int sigprocmask(int how, const sigset_t *_Nullable restrict set,
                           sigset_t *_Nullable restrict oldset);
#include &lt;signal.h&gt;           /* Definition of SIG_* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
/* Prototype for the underlying system call */
int syscall(SYS_rt_sigprocmask, int how,
                           const kernel_sigset_t *_Nullable set,
                           kernel_sigset_t *_Nullable oldset,
                           size_t sigsetsize);
/* Prototype for the legacy system call */
[[deprecated]] int syscall(SYS_sigprocmask, int how,
                           const old_kernel_sigset_t *_Nullable set,
                           old_kernel_sigset_t *_Nullable oldset);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sigprocmask():</p><pre><code>    _POSIX_C_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>sigprocmask</b>() is used to fetch and/or change the signal mask of the calling thread. The signal mask is the set of signals whose delivery is currently blocked for the caller (see also <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7) for more details).</p>
<p>The behavior of the call is dependent on the value of <i>how</i>, as follows.</p>
<dl> 
<dt><b>SIG_BLOCK</b></dt> 
<dd>The set of blocked signals is the union of the current set and the <i>set</i> argument.</dd> 
<dt><b>SIG_UNBLOCK</b></dt> 
<dd>The signals in <i>set</i> are removed from the current set of blocked signals. It is permissible to attempt to unblock a signal which is not blocked.</dd> 
<dt><b>SIG_SETMASK</b></dt> 
<dd>The set of blocked signals is set to the argument <i>set</i>.</dd>
</dl>
<p>If <i>oldset</i> is non-NULL, the previous value of the signal mask is stored in <i>oldset</i>.</p>
<p>If <i>set</i> is NULL, then the signal mask is unchanged (i.e., <i>how</i> is ignored), but the current value of the signal mask is nevertheless returned in <i>oldset</i> (if it is not NULL).</p>
<p>A set of functions for modifying and inspecting variables of type <i>sigset_t</i> (&quot;signal sets&quot;) is described in <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3).</p>
<p>The use of <b>sigprocmask</b>() is unspecified in a multithreaded process; see <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>sigprocmask</b>() returns 0 on success. On failure, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>The <i>set</i> or <i>oldset</i> argument points outside the process's allocated address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Either the value specified in <i>how</i> was invalid or the kernel does not support the size passed in <i>sigsetsize.</i></dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>The kernel's definition of <i>sigset_t</i> differs in size from that used by the C library. In this manual page, the former is referred to as <i>kernel_sigset_t</i> (it is nevertheless named <i>sigset_t</i> in the kernel sources).</p>
<p>The glibc wrapper function for <b>sigprocmask</b>() silently ignores attempts to block the two real-time signals that are used internally by the NPTL threading implementation. See <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7) for details.</p>
<p>The original Linux system call was named <b>sigprocmask</b>(). However, with the addition of real-time signals in Linux 2.2, the fixed-size, 32-bit <i>sigset_t</i> (referred to as <i>old_kernel_sigset_t</i> in this manual page) type supported by that system call was no longer fit for purpose. Consequently, a new system call, <b>rt_sigprocmask</b>(), was added to support an enlarged <i>sigset_t</i> type (referred to as <i>kernel_sigset_t</i> in this manual page). The new system call takes a fourth argument, <i>size_t sigsetsize</i>, which specifies the size in bytes of the signal sets in <i>set</i> and <i>oldset</i>. This argument is currently required to have a fixed architecture specific value (equal to <i>sizeof(kernel_sigset_t)</i>).</p>
<p>The glibc <b>sigprocmask</b>() wrapper function hides these details from us, transparently calling <b>rt_sigprocmask</b>() when the kernel provides it.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>It is not possible to block <b>SIGKILL</b> or <b>SIGSTOP</b>. Attempts to do so are silently ignored.</p>
<p>Each of the threads in a process has its own signal mask.</p>
<p>A child created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) inherits a copy of its parent's signal mask; the signal mask is preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>If <b>SIGBUS</b>, <b>SIGFPE</b>, <b>SIGILL</b>, or <b>SIGSEGV</b> are generated while they are blocked, the result is undefined, unless the signal was generated by <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), or <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3).</p>
<p>See <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3) for details on manipulating signal sets.</p>
<p>Note that it is permissible (although not very useful) to specify both <i>set</i> and <i>oldset</i> as NULL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-pause/">pause</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-sigpending/">sigpending</a></b>(2), <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2), <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3), <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
