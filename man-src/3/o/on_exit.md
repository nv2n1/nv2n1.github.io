---
title: "on_exit(3)"
name: "on_exit"
section: "3"
letter: "o"
url: "/docs/linux/man/3-on_exit/"
description: "on_exit – register a function to be called at normal process termination"
---

<p>on_exit – register a function to be called at normal process termination</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int on_exit(typeof(void (int, void *)) *function, void *arg);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>on_exit():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>on_exit</b>() function registers the given <i>function</i> to be called at normal process termination, whether via <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) or via return from the program's <i>main</i>(). The <i>function</i> is passed the status argument given to the last call to <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) and the <i>arg</i> argument from <b>on_exit</b>().</p>
<p>The same function may be registered multiple times: it is called once for each registration.</p>
<p>When a child process is created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), it inherits copies of its parent's registrations. Upon a successful call to one of the <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) functions, all registrations are removed.</p> <h2>RETURN VALUE</h2>
<p>The <b>on_exit</b>() function returns the value 0 if successful; otherwise, it returns a nonzero value.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>on_exit ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SunOS 4, glibc. Removed in Solaris (SunOS 5). Use the standard <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) instead.</p> <h2>CAVEATS</h2>
<p>By the time <i>function</i> is executed, stack (<i>auto</i>) variables may already have gone out of scope. Therefore, <i>arg</i> should not be a pointer to a stack variable; it may however be a pointer to a heap variable or a global variable.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3), <b>_exit</b>(3), <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3)</p>
