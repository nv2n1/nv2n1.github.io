---
title: "sigsetmask(3)"
name: "sigsetmask"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sigsetmask/"
description: "sigvec, sigblock, sigsetmask, siggetmask, sigmask – BSD signal API"
---

<p>sigvec, sigblock, sigsetmask, siggetmask, sigmask – BSD signal API</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
[[deprecated]] int sigvec(int sig, const struct sigvec *vec,
                          struct sigvec *ovec);
[[deprecated]] int sigmask(int signum);
[[deprecated]] int sigblock(int mask);
[[deprecated]] int sigsetmask(int mask);
[[deprecated]] int siggetmask(void);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>All functions shown above:</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions are provided in glibc as a compatibility interface for programs that make use of the historical BSD signal API. This API is obsolete: new applications should use the POSIX signal API (<b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), etc.).</p>
<p>The <b>sigvec</b>() function sets and/or gets the disposition of the signal <i>sig</i> (like the POSIX <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)). If <i>vec</i> is not NULL, it points to a <i>sigvec</i> structure that defines the new disposition for <i>sig</i>. If <i>ovec</i> is not NULL, it points to a <i>sigvec</i> structure that is used to return the previous disposition of <i>sig</i>. To obtain the current disposition of <i>sig</i> without changing it, specify NULL for <i>vec</i>, and a non-null pointer for <i>ovec</i>.</p>
<p>The dispositions for <b>SIGKILL</b> and <b>SIGSTOP</b> cannot be changed.</p>
<p>The <i>sigvec</i> structure has the following form:</p>

<pre>struct sigvec {
    void (*sv_handler)(int); /* Signal disposition */
    int    sv_mask;          /* Signals to be blocked in handler */
    int    sv_flags;         /* Flags */
};
</pre><p>The <i>sv_handler</i> field specifies the disposition of the signal, and is either: the address of a signal handler function; <b>SIG_DFL</b>, meaning the default disposition applies for the signal; or <b>SIG_IGN</b>, meaning that the signal is ignored.</p>
<p>If <i>sv_handler</i> specifies the address of a signal handler, then <i>sv_mask</i> specifies a mask of signals that are to be blocked while the handler is executing. In addition, the signal for which the handler is invoked is also blocked. Attempts to block <b>SIGKILL</b> or <b>SIGSTOP</b> are silently ignored.</p>
<p>If <i>sv_handler</i> specifies the address of a signal handler, then the <i>sv_flags</i> field specifies flags controlling what happens when the handler is called. This field may contain zero or more of the following flags:</p>
<dl> 
<dt><b>SV_INTERRUPT</b></dt> 
<dd>If the signal handler interrupts a blocking system call, then upon return from the handler the system call is not restarted: instead it fails with the error <b>EINTR</b>. If this flag is not specified, then system calls are restarted by default.</dd> 
<dt><b>SV_RESETHAND</b></dt> 
<dd>Reset the disposition of the signal to the default before calling the signal handler. If this flag is not specified, then the handler remains established until explicitly removed by a later call to <b>sigvec</b>() or until the process performs an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</dd> 
<dt><b>SV_ONSTACK</b></dt> 
<dd>Handle the signal on the alternate signal stack (historically established under BSD using the obsolete <b>sigstack</b>() function; the POSIX replacement is <b><a href="/docs/linux/man/2-sigaltstack/">sigaltstack</a></b>(2)).</dd>
</dl>
<p>The <b>sigmask</b>() macro constructs and returns a &quot;signal mask&quot; for <i>signum</i>. For example, we can initialize the <i>vec.sv_mask</i> field given to <b>sigvec</b>() using code such as the following:</p>

<pre>vec.sv_mask = sigmask(SIGQUIT) | sigmask(SIGABRT);
            /* Block SIGQUIT and SIGABRT during
               handler execution */
</pre><p>The <b>sigblock</b>() function adds the signals in <i>mask</i> to the process's signal mask (like POSIX <i>sigprocmask(SIG_BLOCK)</i>), and returns the process's previous signal mask. Attempts to block <b>SIGKILL</b> or <b>SIGSTOP</b> are silently ignored.</p>
<p>The <b>sigsetmask</b>() function sets the process's signal mask to the value given in <i>mask</i> (like POSIX <i>sigprocmask(SIG_SETMASK)</i>), and returns the process's previous signal mask.</p>
<p>The <b>siggetmask</b>() function returns the process's current signal mask. This call is equivalent to <i>sigblock(0)</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>sigvec</b>() function returns 0 on success; on error, it returns -1 and sets <i>errno</i> to indicate the error.</p>
<p>The <b>sigblock</b>() and <b>sigsetmask</b>() functions return the previous signal mask.</p>
<p>The <b>sigmask</b>() macro returns the signal mask for <i>signum</i>.</p> <h2>ERRORS</h2>
<p>See the ERRORS under <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) and <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sigvec (), sigmask (), sigblock (), sigsetmask (), siggetmask ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>sigvec</b>()</dt> 
 
<dt><b>sigblock</b>()</dt> 
 
<dt><b>sigmask</b>()</dt> 
 
<dt><b>sigsetmask</b>()</dt> 
<dd>4.3BSD.</dd> 
<dt><b>siggetmask</b>()</dt> 
<dd>Unclear origin.</dd> 
<dt><b>sigvec</b>()</dt> 
<dd>Removed in glibc 2.21.</dd>
</dl> <h2>NOTES</h2>
<p>On 4.3BSD, the <b>signal</b>() function provided reliable semantics (as when calling <b>sigvec</b>() with <i>vec.sv_mask</i> equal to 0). On System V, <b>signal</b>() provides unreliable semantics. POSIX.1 leaves these aspects of <b>signal</b>() unspecified. See <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2) for further details.</p>
<p>In order to wait for a signal, BSD and System V both provided a function named <b><a href="/docs/linux/man/3-sigpause/">sigpause</a></b>(3), but this function has a different argument on the two systems. See <b><a href="/docs/linux/man/3-sigpause/">sigpause</a></b>(3) for details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-pause/">pause</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3), <b><a href="/docs/linux/man/3-sigpause/">sigpause</a></b>(3), <b><a href="/docs/linux/man/3-sigset/">sigset</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
