---
title: "timespecisset(3)"
name: "timespecisset"
section: "3"
letter: "t"
url: "/docs/linux/man/3-timespecisset/"
description: "timeradd, timersub, timerclear, timerisset, timercmp, timespecadd, timespecsub, timespecclear, timespecisset, timespeccmp – operations on time structure"
---

<p><code>timeradd</code>, <code>timersub</code>, <code>timerclear</code>, <code>timerisset</code>, <code>timercmp</code>, <code>timespecadd</code>, <code>timespecsub</code>, <code>timespecclear</code>, <code>timespecisset</code>, <code>timespeccmp</code> – operations on time structure</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt; (See libbsd(7) for include usage.)
void
timeradd(struct timeval *a, struct timeval *b, struct timeval *res);
void
timersub(struct timeval *a, struct timeval *b, struct timeval *res);
void
timerclear(struct timeval *tv);
int
timerisset(struct timeval *tv);
int
timercmp(struct timeval *a, struct timeval *b, CMP);
void
timespecadd(struct timespec *a, struct timespec *b, struct timespec *res);
void
timespecsub(struct timespec *a, struct timespec *b, struct timespec *res);
void
timespecclear(struct timespec *ts);
int
timespecisset(struct timespec *ts);
int
timespeccmp(struct timespec *a, struct timespec b, CMP);</code></pre><h2>DESCRIPTION</h2>
<p>These macros are provided for manipulating the <var>timeval</var> and <var>timespec</var> structures described in <a href="/docs/linux/man/3-timeval/">timeval</a>(3bsd).</p>
<p>The <code>timeradd</code>() and <code>timespecadd</code>() macros add the time information stored in <var>a</var> to <var>b</var>, storing the result in <var>res</var>. With <code>timeradd</code>() the results are simplified such that the value of <var>res-&gt;tv_usec</var> is always less than 1,000,000 (1 second). With <code>timespecadd</code>() the <var>res-&gt;tv_nsec</var> member of <var>struct timespec</var> is always less than 1,000,000,000.</p>
<p>The <code>timersub</code>() and <code>timespecsub</code>() macros subtract the time information stored in <var>b</var> from <var>a</var> and store the resulting structure in <var>res</var>.</p>
<p>The <code>timerclear</code>() and <code>timespecclear</code>() macros initialize the structures to midnight (0 hour) January 1st, 1970 (the Epoch). In other words, they set the members of the structure to zero.</p>
<p>The <code>timerisset</code>() and <code>timespecisset</code>() macros return true if the input structure is set to any time value other than the Epoch.</p>
<p>The <code>timercmp</code>() and <code>timespeccmp</code>() macros compare <var>a</var> to <var>b</var> using the comparison operator given in <var>CMP</var>. The result of the comparison is returned.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-timeval/">timeval</a>(3bsd)</p> <h2>HISTORY</h2>
<p>The <code>timeradd</code>() family of macros first appeared in NetBSD 1.1. These were later ported to FreeBSD 2.2.6. The <code>timespec</code>() family of macros first appeared in NetBSD 1.2.</p>
