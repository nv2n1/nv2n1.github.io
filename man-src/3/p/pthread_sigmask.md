---
title: "pthread_sigmask(3)"
name: "pthread_sigmask"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_sigmask/"
description: "pthread_sigmask – examine and change mask of blocked signals"
---

<p>pthread_sigmask – examine and change mask of blocked signals</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int pthread_sigmask(int how, const sigset_t *set, sigset_t *oldset);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>pthread_sigmask():</p><pre><code>    _POSIX_C_SOURCE &gt;= 199506L || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_sigmask</b>() function is just like <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), with the difference that its use in multithreaded programs is explicitly specified by POSIX.1. Other differences are noted in this page.</p>
<p>For a description of the arguments and operation of this function, see <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pthread_sigmask</b>() returns 0; on error, it returns an error number.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_sigmask ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>A new thread inherits a copy of its creator's signal mask.</p>
<p>The glibc <b>pthread_sigmask</b>() function silently ignores attempts to block the two real-time signals that are used internally by the NPTL threading implementation. See <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7) for details.</p> <h2>EXAMPLES</h2>
<p>The program below blocks some signals in the main thread, and then creates a dedicated thread to fetch those signals via <b><a href="/docs/linux/man/3-sigwait/">sigwait</a></b>(3). The following shell session demonstrates its use:</p>

<pre>$<b> ./a.out &amp;</b>
[1] 5423
$<b> kill -QUIT %1</b>
Signal handling thread got signal 3
$<b> kill -USR1 %1</b>
Signal handling thread got signal 10
$<b> kill -TERM %1</b>
[1]+  Terminated              ./a.out
</pre><h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;errno.h&gt;
#include &lt;pthread.h&gt;
#include &lt;signal.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
/* Simple error handling functions */
static void *
sig_thread(void *arg)
{
    sigset_t *set = arg;
    int s, sig;
    for (;;) {
        s = sigwait(set, &amp;sig);
        if (s != 0)
            errc(EXIT_FAILURE, s, &quot;sigwait&quot;);
        printf(&quot;Signal handling thread got signal %d\n&quot;, sig);
    }
}
int
main(void)
{
    pthread_t thread;
    sigset_t set;
    int s;
    /* Block SIGQUIT and SIGUSR1; other threads created by main()
       will inherit a copy of the signal mask.  */
    sigemptyset(&amp;set);
    sigaddset(&amp;set, SIGQUIT);
    sigaddset(&amp;set, SIGUSR1);
    s = pthread_sigmask(SIG_BLOCK, &amp;set, NULL);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_sigmask&quot;);
    s = pthread_create(&amp;thread, NULL, &amp;sig_thread, &amp;set);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_create&quot;);
    /* Main thread carries on to create other threads and/or do
       other work.  */
    pause();            /* Dummy pause so we can test program */
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigpending/">sigpending</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/3-pthread_attr_setsigmask_np/">pthread_attr_setsigmask_np</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/3-pthread_kill/">pthread_kill</a></b>(3), <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
