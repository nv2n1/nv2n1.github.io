---
title: "timerisset(3)"
name: "timerisset"
section: "3"
letter: "t"
url: "/docs/linux/man/3-timerisset/"
description: "timeradd, timersub, timercmp, timerclear, timerisset – timeval operations"
---

<p>timeradd, timersub, timercmp, timerclear, timerisset – timeval operations</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt;
void timeradd(struct timeval *a, struct timeval *b,
              struct timeval *res);
void timersub(struct timeval *a, struct timeval *b,
              struct timeval *res);
void timerclear(struct timeval *tvp);
int timerisset(struct timeval *tvp);
int timercmp(struct timeval *a, struct timeval *b, CMP);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>All functions shown above:</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The macros are provided to operate on <i>timeval</i> structures, defined in <i>&lt;sys/time.h&gt;</i> as:</p>

<pre>struct timeval {
    time_t      tv_sec;     /* seconds */
    suseconds_t tv_usec;    /* microseconds */
};
</pre><p><b>timeradd</b>() adds the time values in <i>a</i> and <i>b</i>, and places the sum in the <i>timeval</i> pointed to by <i>res</i>. The result is normalized such that <i>res-&gt;tv_usec</i> has a value in the range 0 to 999,999.</p>
<p><b>timersub</b>() subtracts the time value in <i>b</i> from the time value in <i>a</i>, and places the result in the <i>timeval</i> pointed to by <i>res</i>. The result is normalized such that <i>res-&gt;tv_usec</i> has a value in the range 0 to 999,999.</p>
<p><b>timerclear</b>() zeros out the <i>timeval</i> structure pointed to by <i>tvp</i>, so that it represents the Epoch: 1970-01-01 00:00:00 +0000 (UTC).</p>
<p><b>timerisset</b>() returns true (nonzero) if either field of the <i>timeval</i> structure pointed to by <i>tvp</i> contains a nonzero value.</p>
<p><b>timercmp</b>() compares the timer values in <i>a</i> and <i>b</i> using the comparison operator <i>CMP</i>, and returns true (nonzero) or false (0) depending on the result of the comparison. Some systems (but not Linux/glibc), have a broken <b>timercmp</b>() implementation, in which <i>CMP</i> of <i>&gt;=</i>, <i>&lt;=</i>, and <i>==</i> do not work; portable applications can instead use</p>

<pre>!timercmp(..., &lt;)
!timercmp(..., &gt;)
!timercmp(..., !=)
</pre><h2>RETURN VALUE</h2>
<p><b>timerisset</b>() and <b>timercmp</b>() return true (nonzero) or false (0).</p> <h2>ERRORS</h2>
<p>No errors are defined.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
