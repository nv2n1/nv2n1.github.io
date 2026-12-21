---

title: "rt_sigpending(2)"
name: "rt_sigpending"
section: "2"
letter: "r"
url: "/docs/linux/man/2-rt_sigpending/"
description: "sigpending, rt_sigpending – examine pending signals"
---

<p>sigpending, rt_sigpending – examine pending signals</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int sigpending(sigset_t *set);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sigpending():</p><pre><code>    _POSIX_C_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>sigpending</b>() returns the set of signals that are pending for delivery to the calling thread (i.e., the signals which have been raised while blocked). The mask of pending signals is returned in <i>set</i>.</p> <h2>RETURN VALUE</h2>
<p><b>sigpending</b>() returns 0 on success. On failure, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>set</i> points to memory which is not a valid part of the process address space.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h3>C library/kernel differences</h3>
<p>The original Linux system call was named <b>sigpending</b>(). However, with the addition of real-time signals in Linux 2.2, the fixed-size, 32-bit <i>sigset_t</i> argument supported by that system call was no longer fit for purpose. Consequently, a new system call, <b>rt_sigpending</b>(), was added to support an enlarged <i>sigset_t</i> type. The new system call takes a second argument, <i>size_t sigsetsize</i>, which specifies the size in bytes of the signal set in <i>set</i>. The glibc <b>sigpending</b>() wrapper function hides these details from us, transparently calling <b>rt_sigpending</b>() when the kernel provides it.</p> <h2>NOTES</h2>
<p>See <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3) for details on manipulating signal sets.</p>
<p>If a signal is both blocked and has a disposition of &quot;ignored&quot;, it is <i>not</i> added to the mask of pending signals when generated.</p>
<p>The set of signals that is pending for a thread is the union of the set of signals that is pending for that thread and the set of signals that is pending for the process as a whole; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</p>
<p>A child created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) initially has an empty pending signal set; the pending signal set is preserved across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>BUGS</h2>
<p>Up to and including glibc 2.2.1, there is a bug in the wrapper function for <b>sigpending</b>() which means that information about pending real-time signals is not correctly returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2), <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
