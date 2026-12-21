---

title: "vhangup(2)"
name: "vhangup"
section: "2"
letter: "v"
url: "/docs/linux/man/2-vhangup/"
description: "vhangup – virtually hangup the current terminal"
---

<p>vhangup – virtually hangup the current terminal</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int vhangup(void);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>vhangup():</p><pre><code>    Since glibc 2.21:
        _DEFAULT_SOURCE
    In glibc 2.19 and 2.20:
        _DEFAULT_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)
    Up to and including glibc 2.19:
        _BSD_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)</code></pre><h2>DESCRIPTION</h2>
<p><b>vhangup</b>() simulates a hangup on the current terminal. This call arranges for other users to have a “clean” terminal at login time.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>The calling process has insufficient privilege to call <b>vhangup</b>(); the <b>CAP_SYS_TTY_CONFIG</b> capability is required.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-init/">init</a></b>(1), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
