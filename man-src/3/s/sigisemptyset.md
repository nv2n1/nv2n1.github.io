---
title: "sigisemptyset(3)"
name: "sigisemptyset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sigisemptyset/"
description: "sigemptyset, sigfillset, sigaddset, sigdelset, sigismember – POSIX signal set operations"
---

<p>sigemptyset, sigfillset, sigaddset, sigdelset, sigismember – POSIX signal set operations</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int sigemptyset(sigset_t *set);
int sigfillset(sigset_t *set);
int sigaddset(sigset_t *set, int signum);
int sigdelset(sigset_t *set, int signum);
int sigismember(const sigset_t *set, int signum);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sigemptyset(), sigfillset(), sigaddset(), sigdelset(), sigismember():</p><pre><code>    _POSIX_C_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions allow the manipulation of POSIX signal sets.</p>
<p><b>sigemptyset</b>() initializes the signal set given by <i>set</i> to empty, with all signals excluded from the set.</p>
<p><b>sigfillset</b>() initializes <i>set</i> to full, including all signals.</p>
<p><b>sigaddset</b>() and <b>sigdelset</b>() add and delete respectively signal <i>signum</i> from <i>set</i>.</p>
<p><b>sigismember</b>() tests whether <i>signum</i> is a member of <i>set</i>.</p>
<p>Objects of type <i>sigset_t</i> must be initialized by a call to either <b>sigemptyset</b>() or <b>sigfillset</b>() before being passed to the functions <b>sigaddset</b>(), <b>sigdelset</b>(), and <b>sigismember</b>() or the additional glibc functions described below (<b>sigisemptyset</b>(), <b>sigandset</b>(), and <b>sigorset</b>()). The results are undefined if this is not done.</p> <h2>RETURN VALUE</h2>
<p><b>sigemptyset</b>(), <b>sigfillset</b>(), <b>sigaddset</b>(), and <b>sigdelset</b>() return 0 on success and -1 on error.</p>
<p><b>sigismember</b>() returns 1 if <i>signum</i> is a member of <i>set</i>, 0 if <i>signum</i> is not a member, and -1 on error.</p>
<p>On error, these functions set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>signum</i> is not a valid signal.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sigemptyset (), sigfillset (), sigaddset (), sigdelset (), sigismember (), sigisemptyset (), sigorset (), sigandset ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2> <h3>GNU</h3>
<p>If the <b>_GNU_SOURCE</b> feature test macro is defined, then <i>&lt;signal.h&gt;</i> exposes three other functions for manipulating signal sets:</p>

<pre><b>int sigisemptyset(const sigset_t *</b><i>set</i><b>);</b>
<b>int sigorset(sigset_t *</b><i>dest</i><b>, const sigset_t *</b><i>left</i><b>,</b>
<b>              const sigset_t *</b><i>right</i><b>);</b>
<b>int sigandset(sigset_t *</b><i>dest</i><b>, const sigset_t *</b><i>left</i><b>,</b>
<b>              const sigset_t *</b><i>right</i><b>);</b></pre>
<p><b>sigisemptyset</b>() returns 1 if <i>set</i> contains no signals, and 0 otherwise.</p>
<p><b>sigorset</b>() places the union of the sets <i>left</i> and <i>right</i> in <i>dest</i>. <b>sigandset</b>() places the intersection of the sets <i>left</i> and <i>right</i> in <i>dest</i>. Both functions return 0 on success, and -1 on failure.</p>
<p>These functions are nonstandard (a few other systems provide similar functions) and their use should be avoided in portable applications.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>When creating a filled signal set, the glibc <b>sigfillset</b>() function does not include the two real-time signals used internally by the NPTL threading implementation. See <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7) for details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigpending/">sigpending</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2)</p>
