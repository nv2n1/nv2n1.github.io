---

title: "wait3(2)"
name: "wait3"
section: "2"
letter: "w"
url: "/docs/linux/man/2-wait3/"
description: "wait3, wait4 – wait for process to change state, BSD style"
---

<p>wait3, wait4 – wait for process to change state, BSD style</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/wait.h&gt;
pid_t wait3(int *_Nullable wstatus, int options,
            struct rusage *_Nullable rusage);
pid_t wait4(pid_t pid, int *_Nullable wstatus, int options,
            struct rusage *_Nullable rusage);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>wait3():</p><pre><code>    Since glibc 2.26:
        _DEFAULT_SOURCE
            || (_XOPEN_SOURCE &gt;= 500 &amp;&amp;
                ! (_POSIX_C_SOURCE &gt;= 200112L
                   || _XOPEN_SOURCE &gt;= 600))
    From glibc 2.19 to glibc 2.25:
        _DEFAULT_SOURCE || _XOPEN_SOURCE &gt;= 500
    glibc 2.19 and earlier:
        _BSD_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><p>wait4():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions are nonstandard; in new programs, the use of <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2) or <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2) is preferable.</p>
<p>The <b>wait3</b>() and <b>wait4</b>() system calls are similar to <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2), but additionally return resource usage information about the child in the structure pointed to by <i>rusage</i>.</p>
<p>Other than the use of the <i>rusage</i> argument, the following <b>wait3</b>() call:</p>

<pre>wait3(wstatus, options, rusage);
</pre><p>is equivalent to:</p>

<pre>waitpid(-1, wstatus, options);
</pre><p>Similarly, the following <b>wait4</b>() call:</p>

<pre>wait4(pid, wstatus, options, rusage);
</pre><p>is equivalent to:</p>

<pre>waitpid(pid, wstatus, options);
</pre><p>In other words, <b>wait3</b>() waits of any child, while <b>wait4</b>() can be used to select a specific child, or children, on which to wait. See <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) for further details.</p>
<p>If <i>rusage</i> is not NULL, the <i>struct rusage</i> to which it points will be filled with accounting information about the child. See <b><a href="/docs/linux/man/2-getrusage/">getrusage</a></b>(2) for details.</p> <h2>RETURN VALUE</h2>
<p>As for <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2).</p> <h2>ERRORS</h2>
<p>As for <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2).</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD.</p>
<p>SUSv1 included a specification of <b>wait3</b>(); SUSv2 included <b>wait3</b>(), but marked it LEGACY; SUSv3 removed it.</p>
<p>Including <i>&lt;sys/time.h&gt;</i> is not required these days, but increases portability. (Indeed, <i>&lt;sys/resource.h&gt;</i> defines the <i>rusage</i> structure with fields of type <i>struct timeval</i> defined in <i>&lt;sys/time.h&gt;</i>.)</p> <h3>C library/kernel differences</h3>
<p>On Linux, <b>wait3</b>() is a library function implemented on top of the <b>wait4</b>() system call.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-getrusage/">getrusage</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
