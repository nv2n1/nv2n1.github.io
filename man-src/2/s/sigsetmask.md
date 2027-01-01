---
title: "sigsetmask(2)"
name: "sigsetmask"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sigsetmask/"
description: "sigsetmask, sigblock – manipulate current signal mask"
---

<p><code>sigsetmask</code>, <code>sigblock</code> – manipulate current signal mask</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int
sigsetmask(int mask);
int
sigblock(int mask);
int
sigmask(int signum);</code></pre><h2>DESCRIPTION</h2>
<p>This interface is made obsolete by:</p>
<p><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a>(2).</p>
<p>The <code>sigsetmask</code>() function sets the current signal mask to the specified <var>mask</var>. Signals are blocked from delivery if the corresponding bit in <var>mask</var> is a 1. The <code>sigblock</code>() function adds the signals in the specified <var>mask</var> to the current signal mask, rather than overwriting it as <code>sigsetmask</code>() does. The macro <code>sigmask</code>() is provided to construct the mask for a given <var>signum</var>.</p>
<p>The system quietly disallows <code>SIGKILL</code> or <code>SIGSTOP</code> to be blocked.</p> <h2>RETURN VALUES</h2>
<p>The <code>sigblock</code>() and <code>sigsetmask</code>() functions return the previous set of masked signals.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-kill/">kill</a>(2), <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2), <a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a>(2), <a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a>(2), sigvec(2), <a href="/docs/linux/man/3-sigsetops/">sigsetops</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>sigsetmask</code>() and <code>sigblock</code>() functions first appeared in 4.2BSD and have been deprecated.</p>
