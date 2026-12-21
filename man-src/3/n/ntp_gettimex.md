---
title: "ntp_gettimex(3)"
name: "ntp_gettimex"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ntp_gettimex/"
description: "ntp_gettime, ntp_gettimex – get time parameters (NTP daemon interface)"
---

<p>ntp_gettime, ntp_gettimex – get time parameters (NTP daemon interface)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/timex.h&gt;
int ntp_gettime(struct ntptimeval *ntv);
int ntp_gettimex(struct ntptimeval *ntv);</code></pre><h2>DESCRIPTION</h2>
<p>Both of these APIs return information to the caller via the <i>ntv</i> argument, a structure of the following type:</p>

<pre>struct ntptimeval {
    struct timeval time;    /* Current time */
    long maxerror;          /* Maximum error */
    long esterror;          /* Estimated error */
    long tai;               /* TAI offset */
    /* Further padding bytes allowing for future expansion */
};
</pre><p>The fields of this structure are as follows:</p>
<dl> 
<dt><i>time</i></dt> 
<dd>The current time, expressed as a <i>timeval</i> structure:</dd>
<dd><pre>struct timeval {
    time_t      tv_sec;   /* Seconds since the Epoch */
    suseconds_t tv_usec;  /* Microseconds */
};
    </pre> </dd></dl>
<dl> 
<dt><i>maxerror</i></dt> 
<dd>Maximum error, in microseconds. This value can be initialized by <b><a href="/docs/linux/man/3-ntp_adjtime/">ntp_adjtime</a></b>(3), and is increased periodically (on Linux: each second), but is clamped to an upper limit (the kernel constant <b>NTP_PHASE_MAX</b>, with a value of 16,000).</dd> 
<dt><i>esterror</i></dt> 
<dd>Estimated error, in microseconds. This value can be set via <b><a href="/docs/linux/man/3-ntp_adjtime/">ntp_adjtime</a></b>(3) to contain an estimate of the difference between the system clock and the true time. This value is not used inside the kernel.</dd> 
<dt><i>tai</i></dt> 
<dd>TAI (Atomic International Time) offset.</dd>
</dl>
<p><b>ntp_gettime</b>() returns an <i>ntptimeval</i> structure in which the <i>time</i>, <i>maxerror</i>, and <i>esterror</i> fields are filled in.</p>
<p><b>ntp_gettimex</b>() performs the same task as <b>ntp_gettime</b>(), but also returns information in the <i>tai</i> field.</p> <h2>RETURN VALUE</h2>
<p>The return values for <b>ntp_gettime</b>() and <b>ntp_gettimex</b>() are as for <b><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></b>(2). Given a correct pointer argument, these functions always succeed.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ntp_gettime (), ntp_gettimex ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>ntp_gettime</b>()</dt> 
<dd>NTP Kernel Application Program Interface.</dd> 
<dt><b>ntp_gettimex</b>()</dt> 
<dd>GNU.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>ntp_gettime</b>()</dt> 
<dd>glibc 2.1.</dd> 
<dt><b>ntp_gettimex</b>()</dt> 
<dd>glibc 2.12.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></b>(2), <b><a href="/docs/linux/man/3-ntp_adjtime/">ntp_adjtime</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
<p><a href="http://www.slac.stanford.edu/comp/unix/package/rtems/src/ssrlApps/ntpNanoclock/api.htm">NTP &quot;Kernel Application Program Interface&quot;</a></p>
