---

title: "adjtime(3)"
name: "adjtime"
section: "3"
letter: "a"
url: "/docs/linux/man/3-adjtime/"
description: "adjtime – correct the time to synchronize the system clock"
---

<p>adjtime – correct the time to synchronize the system clock</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt;
int adjtime(const struct timeval *delta, struct timeval *olddelta);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>adjtime():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>adjtime</b>() function gradually adjusts the system clock (as returned by <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2)). The amount of time by which the clock is to be adjusted is specified in the structure pointed to by <i>delta</i>. This structure has the following form:</p>

<pre>struct timeval {
    time_t      tv_sec;     /* seconds */
    suseconds_t tv_usec;    /* microseconds */
};
</pre><p>If the adjustment in <i>delta</i> is positive, then the system clock is speeded up by some small percentage (i.e., by adding a small amount of time to the clock value in each second) until the adjustment has been completed. If the adjustment in <i>delta</i> is negative, then the clock is slowed down in a similar fashion.</p>
<p>If a clock adjustment from an earlier <b>adjtime</b>() call is already in progress at the time of a later <b>adjtime</b>() call, and <i>delta</i> is not NULL for the later call, then the earlier adjustment is stopped, but any already completed part of that adjustment is not undone.</p>
<p>If <i>olddelta</i> is not NULL, then the buffer that it points to is used to return the amount of time remaining from any previous adjustment that has not yet been completed.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>adjtime</b>() returns 0. On failure, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The adjustment in <i>delta</i> is outside the permitted range.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have sufficient privilege to adjust the time. Under Linux, the <b>CAP_SYS_TIME</b> capability is required.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>adjtime ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD, System V.</p> <h2>NOTES</h2>
<p>The adjustment that <b>adjtime</b>() makes to the clock is carried out in such a manner that the clock is always monotonically increasing. Using <b>adjtime</b>() to adjust the time prevents the problems that could be caused for certain applications (e.g., <b><a href="/docs/linux/man/1-make/">make</a></b>(1)) by abrupt positive or negative jumps in the system time.</p>
<p><b>adjtime</b>() is intended to be used to make small adjustments to the system time. Most systems impose a limit on the adjustment that can be specified in <i>delta</i>. In the glibc implementation, <i>delta</i> must be less than or equal to (INT_MAX / 1000000 - 2) and greater than or equal to (INT_MIN / 1000000 + 2) (respectively 2145 and -2145 seconds on i386).</p> <h2>BUGS</h2>
<p>A longstanding bug meant that if <i>delta</i> was specified as NULL, no valid information about the outstanding clock adjustment was returned in <i>olddelta</i>. (In this circumstance, <b>adjtime</b>() should return the outstanding clock adjustment, without changing it.) This bug is fixed on systems with glibc 2.8 or later and Linux kernel 2.6.26 or later.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></b>(2), <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
