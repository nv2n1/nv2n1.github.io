---

title: "daemon(3)"
name: "daemon"
section: "3"
letter: "d"
url: "/docs/linux/man/3-daemon/"
description: "daemon – run in the background"
---

<p>daemon – run in the background</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int daemon(int nochdir, int noclose);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>daemon():</p><pre><code>    Since glibc 2.21:
        _DEFAULT_SOURCE
    In glibc 2.19 and 2.20:
        _DEFAULT_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)
    Up to and including glibc 2.19:
        _BSD_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>daemon</b>() function is for programs wishing to detach themselves from the controlling terminal and run in the background as system daemons.</p>
<p>If <i>nochdir</i> is zero, <b>daemon</b>() changes the process's current working directory to the root directory (&quot;/&quot;); otherwise, the current working directory is left unchanged.</p>
<p>If <i>noclose</i> is zero, <b>daemon</b>() redirects standard input, standard output, and standard error to <i>/dev/null</i>; otherwise, no changes are made to these file descriptors.</p> <h2>RETURN VALUE</h2>
<p>(This function forks, and if the <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) succeeds, the parent calls <b>_exit</b>(3), so that further errors are seen by the child only.) On success <b>daemon</b>() returns zero. If an error occurs, <b>daemon</b>() returns -1 and sets <i>errno</i> to any of the errors specified for the <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>daemon ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>A similar function appears on the BSDs.</p>
<p>The glibc implementation can also return -1 when <i>/dev/null</i> exists but is not a character device with the expected major and minor numbers. In this case, <i>errno</i> need not be set.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.4BSD.</p> <h2>BUGS</h2>
<p>The GNU C library implementation of this function was taken from BSD, and does not employ the double-fork technique (i.e., <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2)) that is necessary to ensure that the resulting daemon process is not a session leader. Instead, the resulting daemon <i>is</i> a session leader. On systems that follow System V semantics (e.g., Linux), this means that if the daemon opens a terminal that is not already a controlling terminal for another session, then that terminal will inadvertently become the controlling terminal for the daemon.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-setsid/">setsid</a></b>(2), <b><a href="/docs/linux/man/7-daemon/">daemon</a></b>(7), <b><a href="/docs/linux/man/8-logrotate/">logrotate</a></b>(8)</p>
