---
title: "sched_getcpu(3)"
name: "sched_getcpu"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sched_getcpu/"
description: "sched_getcpu – determine CPU on which the calling thread is running"
---

<p>sched_getcpu – determine CPU on which the calling thread is running</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sched.h&gt;
int sched_getcpu(void);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sched_getcpu():</p><pre><code>    Since glibc 2.14:
        _GNU_SOURCE
    Before glibc 2.14:
        _BSD_SOURCE || _SVID_SOURCE
            /* _GNU_SOURCE also suffices */</code></pre><h2>DESCRIPTION</h2>
<p><b>sched_getcpu</b>() returns the number of the CPU on which the calling thread is currently executing.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sched_getcpu</b>() returns a nonnegative CPU number. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOSYS</b></dt> 
<dd>This kernel does not implement <b><a href="/docs/linux/man/2-getcpu/">getcpu</a></b>(2).</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sched_getcpu ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.6.</p> <h2>NOTES</h2>
<p>The call</p>

<pre>cpu = sched_getcpu();
</pre><p>is equivalent to the following <b><a href="/docs/linux/man/2-getcpu/">getcpu</a></b>(2) call:</p>

<pre>int c, s;
s = getcpu(&amp;c, NULL);
cpu = (s == -1) ? s : c;
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getcpu/">getcpu</a></b>(2), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
