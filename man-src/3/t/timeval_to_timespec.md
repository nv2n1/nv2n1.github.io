---
title: "timeval_to_timespec(3)"
name: "timeval_to_timespec"
section: "3"
letter: "t"
url: "/docs/linux/man/3-timeval_to_timespec/"
description: "TIMEVAL_TO_TIMESPEC, TIMESPEC_TO_TIMEVAL – convert between time structures"
---

<p>TIMEVAL_TO_TIMESPEC, TIMESPEC_TO_TIMEVAL – convert between time structures</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE
#include &lt;sys/time.h&gt;
void TIMEVAL_TO_TIMESPEC(const struct timeval *tv, struct timespec *ts);
void TIMESPEC_TO_TIMEVAL(struct timeval *tv, const struct timespec *ts);</code></pre><h2>DESCRIPTION</h2>
<p>These macros convert from a <b><a href="/docs/linux/man/3-timeval/">timeval</a></b>(3type) to a <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3type) structure, and vice versa, respectively.</p>
<p>This is especially useful for writing interfaces that receive a type, but are implemented with calls to functions that receive the other one.</p> <h2>STANDARDS</h2>
<p>GNU, BSD.</p>
