---
title: "usleep(3)"
name: "usleep"
section: "3"
letter: "u"
url: "/docs/linux/man/3-usleep/"
description: "usleep – suspend execution for microsecond intervals"
---

<p>usleep – suspend execution for microsecond intervals</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int usleep(useconds_t usec);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>usleep():</p><pre><code>    Since glibc 2.12:
        (_XOPEN_SOURCE &gt;= 500) &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200809L)
            || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
            || /* glibc &lt;= 2.19: */ _BSD_SOURCE
    Before glibc 2.12:
        _BSD_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p>The <b>usleep</b>() function suspends execution of the calling thread for (at least) <i>usec</i> microseconds. The sleep may be lengthened slightly by any system activity or by the time spent processing the call or by the granularity of system timers.</p> <h2>RETURN VALUE</h2>
<p>The <b>usleep</b>() function returns 0 on success. On error, -1 is returned, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINTR</b></dt> 
<dd>Interrupted by a signal; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>usec</i> is greater than or equal to <b>1000000</b>. (On systems where that is considered an error.)</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>usleep ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD, POSIX.1-2001. POSIX.1-2001 declares it obsolete, suggesting <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2) instead. Removed in POSIX.1-2008.</p>
<p>On the original BSD implementation, and before glibc 2.2.2, the return type of this function is <i>void</i>. The POSIX version returns <i>int</i>, and this is also the prototype used since glibc 2.2.2.</p>
<p>Only the <b>EINVAL</b> error return is documented by SUSv2 and POSIX.1-2001.</p> <h2>CAVEATS</h2>
<p>The interaction of this function with the <b>SIGALRM</b> signal, and with other timer functions such as <b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2), <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3), <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2), <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/2-timer_delete/">timer_delete</a></b>(2), <b><a href="/docs/linux/man/2-timer_getoverrun/">timer_getoverrun</a></b>(2), <b><a href="/docs/linux/man/2-timer_gettime/">timer_gettime</a></b>(2), <b><a href="/docs/linux/man/2-timer_settime/">timer_settime</a></b>(2), <b><a href="/docs/linux/man/3-ualarm/">ualarm</a></b>(3) is unspecified.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2), <b><a href="/docs/linux/man/2-getitimer/">getitimer</a></b>(2), <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2), <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3), <b><a href="/docs/linux/man/3-ualarm/">ualarm</a></b>(3), <b>useconds_t</b>(3type), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
