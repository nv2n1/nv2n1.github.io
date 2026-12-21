---
title: "profil(3)"
name: "profil"
section: "3"
letter: "p"
url: "/docs/linux/man/3-profil/"
description: "profil – execution time profile"
---

<p>profil – execution time profile</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int profil(unsigned short *buf, size_t bufsiz,
           size_t offset, unsigned int scale);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>profil():</p><pre><code>    Since glibc 2.21:
        _DEFAULT_SOURCE
    In glibc 2.19 and 2.20:
        _DEFAULT_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)
    Up to and including glibc 2.19:
        _BSD_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)</code></pre><h2>DESCRIPTION</h2>
<p>This routine provides a means to find out in what areas your program spends most of its time. The argument <i>buf</i> points to <i>bufsiz</i> bytes of core. Every virtual 10 milliseconds, the user's program counter (PC) is examined: <i>offset</i> is subtracted and the result is multiplied by <i>scale</i> and divided by 65536. If the resulting value is less than <i>bufsiz</i>, then the corresponding entry in <i>buf</i> is incremented. If <i>buf</i> is NULL, profiling is disabled.</p> <h2>RETURN VALUE</h2>
<p>Zero is always returned.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>profil ()</td> <td>Thread safety</td> <td>MT-Unsafe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Similar to a call in SVr4.</p> <h2>BUGS</h2>
<p><b>profil</b>() cannot be used on a program that also uses <b>ITIMER_PROF</b> interval timers (see <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2)).</p>
<p>True kernel profiling provides more accurate results.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gprof/">gprof</a></b>(1), <b><a href="/docs/linux/man/1-sprof/">sprof</a></b>(1), <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2)</p>
