---
title: "ualarm(3)"
name: "ualarm"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ualarm/"
description: "ualarm – schedule signal after given number of microseconds"
---

<p>ualarm – schedule signal after given number of microseconds</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
useconds_t ualarm(useconds_t usecs, useconds_t interval);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>ualarm():</p><pre><code>    Since glibc 2.12:
        (_XOPEN_SOURCE &gt;= 500) &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200809L)
            || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
            || /* glibc &lt;= 2.19: */ _BSD_SOURCE
    Before glibc 2.12:
        _BSD_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ualarm</b>() function causes the signal <b>SIGALRM</b> to be sent to the invoking process after (not less than) <i>usecs</i> microseconds. The delay may be lengthened slightly by any system activity or by the time spent processing the call or by the granularity of system timers.</p>
<p>Unless caught or ignored, the <b>SIGALRM</b> signal will terminate the process.</p>
<p>If the <i>interval</i> argument is nonzero, further <b>SIGALRM</b> signals will be sent every <i>interval</i> microseconds after the first.</p> <h2>RETURN VALUE</h2>
<p>This function returns the number of microseconds remaining for any alarm that was previously set, or 0 if no alarm was pending.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINTR</b></dt> 
<dd>Interrupted by a signal; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>usecs</i> or <i>interval</i> is not smaller than <b>1000000</b>. (On systems where that is considered an error.)</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ualarm ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD, POSIX.1-2001. POSIX.1-2001 marks it as obsolete. Removed in POSIX.1-2008.</p>
<p>4.3BSD, SUSv2, and POSIX do not define any errors.</p>
<p>POSIX.1-2001 does not specify what happens if the <i>usecs</i> argument is 0. On Linux (and probably most other systems), the effect is to cancel any pending alarm.</p>
<p>The type <i>useconds_t</i> is an unsigned integer type capable of holding integers in the range [0,1000000]. On the original BSD implementation, and in glibc before glibc 2.1, the arguments to <b>ualarm</b>() were instead typed as <i>unsigned int</i>. Programs will be more portable if they never mention <i>useconds_t</i> explicitly.</p>
<p>The interaction of this function with other timer functions such as <b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2), <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3), <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2), <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/2-timer_delete/">timer_delete</a></b>(2), <b><a href="/docs/linux/man/2-timer_getoverrun/">timer_getoverrun</a></b>(2), <b><a href="/docs/linux/man/2-timer_gettime/">timer_gettime</a></b>(2), <b><a href="/docs/linux/man/2-timer_settime/">timer_settime</a></b>(2), <b><a href="/docs/linux/man/3-usleep/">usleep</a></b>(3) is unspecified.</p>
<p>This function is obsolete. Use <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2) or POSIX interval timers (<b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), etc.) instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2), <b><a href="/docs/linux/man/2-getitimer/">getitimer</a></b>(2), <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2), <b><a href="/docs/linux/man/3-usleep/">usleep</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
