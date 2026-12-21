---

title: "difftime(3)"
name: "difftime"
section: "3"
letter: "d"
url: "/docs/linux/man/3-difftime/"
description: "difftime – calculate time difference"
---

<p>difftime – calculate time difference</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
double difftime(time_t time1, time_t time0);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>difftime</b>() function returns the number of seconds elapsed between time <i>time1</i> and time <i>time0</i>, represented as a <i>double</i>. Each time is a count of seconds.</p>
<p><i>difftime(b, a)</i> acts like <i>(b-a)</i> except that the result does not overflow and is rounded to <i>double</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>difftime ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), <b><a href="/docs/linux/man/3-gmtime/">gmtime</a></b>(3), <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3)</p>
