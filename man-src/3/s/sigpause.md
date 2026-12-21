---
title: "sigpause(3)"
name: "sigpause"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sigpause/"
description: "sigpause – atomically release blocked signals and wait for interrupt"
---

<p>sigpause – atomically release blocked signals and wait for interrupt</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
[[deprecated]] int sigpause(int sigmask);  /* BSD (but see VERSIONS) */
[[deprecated]] int sigpause(int sig);      /* POSIX.1 / SysV / UNIX 95 */</code></pre><h2>DESCRIPTION</h2>
<p>Don't use this function. Use <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2) instead.</p>
<p>The function <b>sigpause</b>() is designed to wait for some signal. It changes the process's signal mask (set of blocked signals), and then waits for a signal to arrive. Upon arrival of a signal, the original signal mask is restored.</p> <h2>RETURN VALUE</h2>
<p>If <b>sigpause</b>() returns, it was interrupted by a signal and the return value is -1 with <i>errno</i> set to <b>EINTR</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sigpause ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On Linux, this routine is a system call only on the Sparc (sparc64) architecture.</p>
<p>glibc uses the BSD version if the <b>_BSD_SOURCE</b> feature test macro is defined and none of <b>_POSIX_SOURCE</b>, <b>_POSIX_C_SOURCE</b>, <b>_XOPEN_SOURCE</b>, <b>_GNU_SOURCE</b>, or <b>_SVID_SOURCE</b> is defined. Otherwise, the System V version is used, and feature test macros must be defined as follows to obtain the declaration:</p>
<dl> 
<dt>•</dt> 
<dd>Since glibc 2.26: _XOPEN_SOURCE &gt;= 500</dd> 
<dt>•</dt> 
<dd>glibc 2.25 and earlier: _XOPEN_SOURCE</dd>
</dl>
<p>Since glibc 2.19, only the System V version is exposed by <i>&lt;signal.h&gt;</i>; applications that formerly used the BSD <b>sigpause</b>() should be amended to use <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001. Obsoleted in POSIX.1-2008.</p>
<p>The classical BSD version of this function appeared in 4.2BSD. It sets the process's signal mask to <i>sigmask</i>. UNIX 95 standardized the incompatible System V version of this function, which removes only the specified signal <i>sig</i> from the process's signal mask. The unfortunate situation with two incompatible functions with the same name was solved by the <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2) function, that takes a <i>sigset_t *</i> argument (instead of an <i>int</i>).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2), <b><a href="/docs/linux/man/3-sigblock/">sigblock</a></b>(3), <b><a href="/docs/linux/man/3-sigvec/">sigvec</a></b>(3), <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)</p>
