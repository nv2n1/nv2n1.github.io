---
title: "pthread_kill(3)"
name: "pthread_kill"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_kill/"
description: "pthread_kill – send a signal to a thread"
---

<p>pthread_kill – send a signal to a thread</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int pthread_kill(pthread_t thread, int sig);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>pthread_kill():</p><pre><code>    _POSIX_C_SOURCE &gt;= 199506L || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_kill</b>() function sends the signal <i>sig</i> to <i>thread</i>, a thread in the same process as the caller. The signal is asynchronously directed to <i>thread</i>.</p>
<p>If <i>sig</i> is 0, then no signal is sent, but error checking is still performed.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pthread_kill</b>() returns 0; on error, it returns an error number, and no signal is sent.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid signal was specified.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_kill ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The glibc implementation of <b>pthread_kill</b>() gives an error (<b>EINVAL</b>) on attempts to send either of the real-time signals used internally by the NPTL threading implementation. See <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7) for details.</p>
<p>POSIX.1-2008 recommends that if an implementation detects the use of a thread ID after the end of its lifetime, <b>pthread_kill</b>() should return the error <b>ESRCH</b>. The glibc implementation returns this error in the cases where an invalid thread ID can be detected. But note also that POSIX says that an attempt to use a thread ID whose lifetime has ended produces undefined behavior, and an attempt to use an invalid thread ID in a call to <b>pthread_kill</b>() can, for example, cause a segmentation fault.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>Signal dispositions are process-wide: if a signal handler is installed, the handler will be invoked in the thread <i>thread</i>, but if the disposition of the signal is &quot;stop&quot;, &quot;continue&quot;, or &quot;terminate&quot;, this action will affect the whole process.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigpending/">sigpending</a></b>(2), <b><a href="/docs/linux/man/3-pthread_self/">pthread_self</a></b>(3), <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3), <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
