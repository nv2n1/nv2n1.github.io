---

title: "ssetmask(2)"
name: "ssetmask"
section: "2"
letter: "s"
url: "/docs/linux/man/2-ssetmask/"
description: "sgetmask, ssetmask – manipulation of signal mask (obsolete)"
---

<p>sgetmask, ssetmask – manipulation of signal mask (obsolete)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
[[deprecated]] long syscall(SYS_sgetmask, void);
[[deprecated]] long syscall(SYS_ssetmask, long newmask);</code></pre><h2>DESCRIPTION</h2>
<p>These system calls are obsolete. <i>Do not use them</i>; use <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2) instead.</p>
<p><b>sgetmask</b>() returns the signal mask of the calling process.</p>
<p><b>ssetmask</b>() sets the signal mask of the calling process to the value given in <i>newmask</i>. The previous signal mask is returned.</p>
<p>The signal masks dealt with by these two system calls are plain bit masks (unlike the <i>sigset_t</i> used by <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2)); use <b><a href="/docs/linux/man/3-sigmask/">sigmask</a></b>(3) to create and inspect these masks.</p> <h2>RETURN VALUE</h2>
<p><b>sgetmask</b>() always successfully returns the signal mask. <b>ssetmask</b>() always succeeds, and returns the previous signal mask.</p> <h2>ERRORS</h2>
<p>These system calls always succeed.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Since Linux 3.16, support for these system calls is optional, depending on whether the kernel was built with the <b>CONFIG_SGETMASK_SYSCALL</b> option.</p> <h2>NOTES</h2>
<p>These system calls are unaware of signal numbers greater than 31 (i.e., real-time signals).</p>
<p>These system calls do not exist on x86-64.</p>
<p>It is not possible to block <b>SIGSTOP</b> or <b>SIGKILL</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
