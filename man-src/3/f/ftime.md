---

title: "ftime(3)"
name: "ftime"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ftime/"
description: "ftime – return date and time"
---

<p>ftime – return date and time</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/timeb.h&gt;
[[deprecated]] int ftime(struct timeb *tp);</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE</b>: This function is no longer provided by the GNU C library. Use <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) instead.</p>
<p>This function returns the current time as seconds and milliseconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC). The time is returned in <i>tp</i>, which is declared as follows:</p>

<pre>struct timeb {
    time_t         time;
    unsigned short millitm;
    short          timezone;
    short          dstflag;
};
</pre><p>Here <i>time</i> is the number of seconds since the Epoch, and <i>millitm</i> is the number of milliseconds since <i>time</i> seconds since the Epoch. The <i>timezone</i> field is the local timezone measured in minutes of time west of Greenwich (with a negative value indicating minutes east of Greenwich). The <i>dstflag</i> field is a flag that, if nonzero, indicates that Daylight Saving time applies locally during the appropriate part of the year.</p>
<p>POSIX.1-2001 says that the contents of the <i>timezone</i> and <i>dstflag</i> fields are unspecified; avoid relying on them.</p> <h2>RETURN VALUE</h2>
<p>This function always returns 0. (POSIX.1-2001 specifies, and some systems document, a -1 error return.)</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ftime ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.2BSD. Marked as LEGACY in POSIX.1-2001; removed in POSIX.1-2008. Removed in glibc 2.33.</p>
<p>This function is obsolete. Don't use it. If the time in seconds suffices, <b><a href="/docs/linux/man/2-time/">time</a></b>(2) can be used; <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2) gives microseconds; <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) gives nanoseconds but is not as widely available.</p> <h2>BUGS</h2>
<p>Early glibc2 is buggy and returns 0 in the <i>millitm</i> field; glibc 2.1.1 is correct again.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-time/">time</a></b>(2)</p>
