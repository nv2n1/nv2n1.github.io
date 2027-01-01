---
title: "pmtimevalTotimespec(3)"
name: "pmtimevaltotimespec"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmtimevaltotimespec/"
description: "pmtimevalNow, pmtimevalInc, pmtimevalDec, pmtimevalAdd, pmtimevalSub, pmtimevalToReal, pmtimevalFromReal, pmtimevalTotimespec, pmtimevalPrint – helper routines for time stored as a struct timeval"
---

<p><b>pmtimevalNow</b>, <b>pmtimevalInc</b>, <b>pmtimevalDec</b>, <b>pmtimevalAdd</b>, <b>pmtimevalSub</b>, <b>pmtimevalToReal</b>, <b>pmtimevalFromReal</b>, <b>pmtimevalTotimespec</b>, <b>pmtimevalPrint</b> - helper routines for time stored as a struct timeval</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>void pmtimevalNow(struct timeval *<i>tv</i>); <br/> void pmtimevalInc(struct timeval *<i>ap</i>, const struct timeval *<i>bp</i>); <br/> void pmtimevalDec(struct timeval *<i>ap</i>, const struct timeval *<i>bp</i>); <br/> double pmtimevalAdd(const struct timeval *<i>ap</i>, <br/> const struct timeval *<i>bp</i>); <br/> <br/> double pmtimevalSub(const struct timeval *<i>ap</i>, <br/> const struct timeval *<i>bp</i>); <br/> <br/> double pmtimevalToReal(const struct timeval *<i>val</i>); <br/> void pmtimevalFromReal(double <i>secs</i>, struct timeval *<i>val</i>); <br/> void pmtimevalTotimespec(struct timeval *<i>tvp</i>, struct timespec *<i>tsp</i>); <br/> void pmtimevalPrint(FILE *<i>f</i>, const struct timeval *<i>tp</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmtimevalNow</b> is a platform-independent method that returns the current system time since the Epoch in <i>tv</i>.</p>
<p><b>pmtimevalInc</b> adds the time in <i>ap</i> to the time in <i>bp</i> and stores the result in <i>ap</i>. Similarly <b>pmtimevalDec</b> subtracts the time in <i>bp</i> from the time in <i>ap</i> and stores the result in <i>ap</i>.</p>
<p><b>pmtimevalAdd</b> (and <b>pmtimevalSub</b>) add (and subtract) times and return the result as a double value. The time in the <i>ap</i> argument is not changed.</p>
<p><b>pmtimevalToReal</b> converts the time in <i>tp</i> to an equivalent double value. <b>pmtimevalFromReal</b> provides the reverse conversion, taking the time in <i>secs</i> and returning the equivalent time in <i>val</i>.</p>
<p><b>pmtimevalTotimespec</b> converts the struct timeval <i>tvp</i> into an equivalent struct timespec <i>tsp</i> (modulo rounding microseconds up to nanoseconds).</p>
<p><b>pmtimevalPrint</b> prints the timestamp from <i>tp</i> on the stream <i>f</i> in the local time (as returned by <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3)) in the format HH:MM:SS.XXX.</p> <h2>NOTES</h2>
<p>For variants of these interfaces using nanosecond precision and the timespec structure, refer to <b>pmtimespecNow</b>(3).</p> <h2>COMPATIBILITY</h2>
<p>Prior to PCP 7.0 the routine <b>pmtimevalPrint</b> was called <b>pmPrintStamp</b>. To support PMAPI transition, the old routine can still be used if applications are recompiled with <b>-DPMAPI_VERSION=2</b>.</p>
<p><b>pmPrintStamp</b> is now deprecated and compile-time support for this routine name will be removed in a future release.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3) and <b>pmtimespecNow</b>(3).</p>
