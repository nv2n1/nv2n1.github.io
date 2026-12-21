---

title: "getdtablesize(3)"
name: "getdtablesize"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdtablesize/"
description: "getdtablesize – get file descriptor table size"
---

<p>getdtablesize – get file descriptor table size</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int getdtablesize(void);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getdtablesize():</p><pre><code>    Since glibc 2.20:
        _DEFAULT_SOURCE || ! (_POSIX_C_SOURCE &gt;= 200112L)
    glibc 2.12 to glibc 2.19:
        _BSD_SOURCE || ! (_POSIX_C_SOURCE &gt;= 200112L)
    Before glibc 2.12:
        _BSD_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p><b>getdtablesize</b>() returns the maximum number of files a process can have open, one more than the largest possible value for a file descriptor.</p> <h2>RETURN VALUE</h2>
<p>The current limit on the number of open files per process.</p> <h2>ERRORS</h2>
<p>On Linux, <b>getdtablesize</b>() can return any of the errors described for <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2); see VERSIONS below.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getdtablesize ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The glibc version of <b>getdtablesize</b>() calls <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2) and returns the current <b>RLIMIT_NOFILE</b> limit, or <b>OPEN_MAX</b> when that fails.</p>
<p>Portable applications should employ <i>sysconf(_SC_OPEN_MAX)</i> instead of this call.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr4, 4.4BSD (first appeared in 4.2BSD).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-dup/">dup</a></b>(2), <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2)</p>
