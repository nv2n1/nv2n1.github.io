---

title: "getpt(3)"
name: "getpt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpt/"
description: "getpt – open a new pseudoterminal master"
---

<p>getpt – open a new pseudoterminal master</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;stdlib.h&gt;
int getpt(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>getpt</b>() opens a new pseudoterminal device and returns a file descriptor that refers to that device. It is equivalent to opening the pseudoterminal multiplexer device</p>

<pre>open(&quot;/dev/ptmx&quot;, O_RDWR);
</pre><p>on Linux systems, though the pseudoterminal multiplexer device is located elsewhere on some systems that use the GNU C library.</p> <h2>RETURN VALUE</h2>
<p><b>getpt</b>() returns an open file descriptor upon successful completion. Otherwise, it returns -1 and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p><b>getpt</b>() can fail with various errors described in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getpt ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>Use <b><a href="/docs/linux/man/3-posix_openpt/">posix_openpt</a></b>(3) instead.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-grantpt/">grantpt</a></b>(3), <b><a href="/docs/linux/man/3-posix_openpt/">posix_openpt</a></b>(3), <b><a href="/docs/linux/man/3-ptsname/">ptsname</a></b>(3), <b><a href="/docs/linux/man/3-unlockpt/">unlockpt</a></b>(3), <b><a href="/docs/linux/man/4-ptmx/">ptmx</a></b>(4), <b><a href="/docs/linux/man/7-pty/">pty</a></b>(7)</p>
