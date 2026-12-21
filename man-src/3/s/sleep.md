---
title: "sleep(3)"
name: "sleep"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sleep/"
description: "sleep – sleep for a specified number of seconds"
---

<p>sleep – sleep for a specified number of seconds</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
unsigned int sleep(unsigned int seconds);</code></pre><h2>DESCRIPTION</h2>
<p><b>sleep</b>() causes the calling thread to sleep either until the number of real-time seconds specified in <i>seconds</i> have elapsed or until a signal arrives which is not ignored.</p> <h2>RETURN VALUE</h2>
<p>Zero if the requested time has elapsed, or the number of seconds left to sleep, if the call was interrupted by a signal handler.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sleep ()</td> <td>Thread safety</td> <td>MT-Unsafe sig:SIGCHLD/linux</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On Linux, <b>sleep</b>() is implemented via <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2). See the <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2) man page for a discussion of the clock used.</p>
<p>On some systems, <b>sleep</b>() may be implemented using <b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2) and <b>SIGALRM</b> (POSIX.1 permits this); mixing calls to <b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2) and <b>sleep</b>() is a bad idea.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>CAVEATS</h2>
<p>Using <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3) from a signal handler or modifying the handling of <b>SIGALRM</b> while sleeping will cause undefined results.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sleep/">sleep</a></b>(1), <b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2), <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
