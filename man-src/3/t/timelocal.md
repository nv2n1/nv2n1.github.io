---
title: "timelocal(3)"
name: "timelocal"
section: "3"
letter: "t"
url: "/docs/linux/man/3-timelocal/"
description: "timegm, timelocal – inverses of gmtime and localtime"
---

<p>timegm, timelocal – inverses of gmtime and localtime</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
[[deprecated]] time_t timelocal(struct tm *tm);
time_t timegm(struct tm *tm);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>timelocal(), timegm():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>timelocal</b>() and <b>timegm</b>() are the inverses of <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3) and <b><a href="/docs/linux/man/3-gmtime/">gmtime</a></b>(3). Both functions take a broken-down time and convert it to calendar time (seconds since the Epoch, 1970-01-01 00:00:00 +0000, UTC). The difference between the two functions is that <b>timelocal</b>() takes the local timezone into account when doing the conversion, while <b>timegm</b>() takes the input value to be Coordinated Universal Time (UTC).</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the calendar time (seconds since the Epoch), expressed as a value of type <i>time_t</i>. On error, they return the value <i>(time_t) -1</i> and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The result cannot be represented.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>timelocal (), timegm ()</td> <td>Thread safety</td> <td>MT-Safe env locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>GNU, BSD.</p>
<p>The <b>timelocal</b>() function is equivalent to the POSIX standard function <b><a href="/docs/linux/man/3-mktime/">mktime</a></b>(3). There is no reason to ever use it.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gmtime/">gmtime</a></b>(3), <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3), <b><a href="/docs/linux/man/3-mktime/">mktime</a></b>(3), <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3)</p>
