---
title: "pthread_sigqueue(3)"
name: "pthread_sigqueue"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_sigqueue/"
description: "pthread_sigqueue – queue a signal and data to a thread"
---

<p>pthread_sigqueue – queue a signal and data to a thread</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
#include &lt;pthread.h&gt;
int pthread_sigqueue(pthread_t thread, int sig,
                     const union sigval value);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>pthread_sigqueue():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_sigqueue</b>() function performs a similar task to <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), but, rather than sending a signal to a process, it sends a signal to a thread in the same process as the calling thread.</p>
<p>The <i>thread</i> argument is the ID of a thread in the same process as the caller. The <i>sig</i> argument specifies the signal to be sent. The <i>value</i> argument specifies data to accompany the signal; see <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3) for details.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pthread_sigqueue</b>() returns 0; on error, it returns an error number.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The limit of signals which may be queued has been reached. (See <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7) for further information.)</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>sig</i> was invalid.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>pthread_sigqueue</b>() is not supported on this system.</dd> 
<dt><b>ESRCH</b></dt> 
<dd><i>thread</i> is not valid.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_sigqueue ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The glibc implementation of <b>pthread_sigqueue</b>() gives an error (<b>EINVAL</b>) on attempts to send either of the real-time signals used internally by the NPTL threading implementation. See <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7) for details.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.11.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-rt_tgsigqueueinfo/">rt_tgsigqueueinfo</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3), <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), <b><a href="/docs/linux/man/3-sigwait/">sigwait</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
