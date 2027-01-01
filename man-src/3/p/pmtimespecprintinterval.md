---
title: "pmtimespecPrintInterval(3)"
name: "pmtimespecprintinterval"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmtimespecprintinterval/"
description: "pmtimespecPrintInterval – helper routines for time stored as a struct timespec"
---

<p><b>pmtimespecNow</b>, <b>pmtimespecInc</b>, <b>pmtimespecDec</b>, <b>pmtimespecAdd</b>, <b>pmtimespecSub</b>, <b>pmtimespecToReal</b>, <b>pmtimespecFromReal</b>, <b>pmtimespecTotimeval</b>, <b>pmtimespecPrint</b>, <b>pmtimespecPrintInterval</b> - helper routines for time stored as a struct timespec</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>void pmtimespecNow(struct timespec *<i>tp</i>); <br/> void pmtimespecInc(struct timespec *<i>ap</i>, const struct timespec *<i>bp</i>); <br/> void pmtimespecDec(struct timespec *<i>ap</i>, const struct timespec *<i>bp</i>); <br/> double pmtimespecAdd(const struct timespec *<i>ap</i>, <br/> const struct timespec *<i>bp</i>); <br/> <br/> double pmtimespecSub(const struct timespec *<i>ap</i>, <br/> const struct timespec *<i>bp</i>); <br/> <br/> double pmtimespecToReal(const struct timespec *<i>tp</i>); <br/> void pmtimespecFromReal(double <i>secs</i>, struct timespec *<i>tp</i>); <br/> void pmtimespecTotimeval(struct timespec *<i>tsp, </i>struct timeval *<i>tvp</i>); <br/> void pmtimespecPrint(FILE *<i>f</i>, const struct timespec *<i>tp</i>); <br/> void pmtimespecPrintInterval(FILE *<i>f</i>, const struct timespec *<i>tp</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmtimespecNow</b> is a platform-independent method that returns the current system time since the Epoch in <i>tp</i>.</p>
<p><b>pmtimespecInc</b> adds the time in <i>ap</i> to the time in <i>bp</i> and stores the result in <i>ap</i>. Similarly <b>pmtimespecDec</b> subtracts the time in <i>bp</i> from the time in <i>ap</i> and stores the result in <i>ap</i>.</p>
<p><b>pmtimespecAdd</b> (and <b>pmtimespecSub</b>) add (and subtract) times and return the result as a double value. The time in the <i>ap</i> argument is not changed.</p>
<p><b>pmtimespecToReal</b> converts the time in <i>tp</i> to an equivalent double value. <b>pmtimespecFromReal</b> provides the reverse conversion, taking the time in <i>secs</i> and returning the equivalent time in <i>tp</i>.</p>
<p><b>pmtimespecTotimeval</b> converts the struct timespec <i>tsp</i> into an equivalent struct timeval <i>tvp</i> (modulo nanosecond to microsecond truncation).</p>
<p>For <b>pmtimespecAdd</b>, <b>pmtimespecSub</b>, <b>pmtimespecToReal</b> and <b>pmtimespecFromReal</b> there is an issue of numerical precision. If the <b>double</b> result or operand has more than 6 decimal digits of precision in the seconds part of the value, then the fractional value is converted to microseconds before arithmetic computations, so the nanoseconds field is only accurate to 6 decimal digits in this case.</p>
<p><b>pmtimespecPrint</b> prints the timestamp from <i>tp</i> on the stream <i>f</i> in the local time (as returned by <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3)) in the format HH:MM:SS.XXXXXXXXX.</p>
<p><b>pmtimespecPrintInterval</b> prints the interval from <i>tp</i> on the stream <i>f</i> in a minimalist format [[HH<b>h</b>]MM<b>m</b>]SS[.XXXXXXXXX]<b>s</b> where the hours, minutes and nanoseconds are only reported if they are non-zero, and any trailing zeroes in the nanoseconds are omitted. For example if tp-&gt;tv_sec was 75 and tp-&gt;tv_nsec was 51000000 then the output would be <b>1h15.51s</b>.</p> <h2>NOTES</h2>
<p>For variants of these interfaces using microsecond precision and the timeval structure, refer to <b>pmtimevalNow</b>(3).</p> <h2>COMPATIBILITY</h2>
<p>Prior to PCP 7.0 the routine <b>pmtimespecPrint</b> was called <b>pmPrintHighResStamp</b>. To support PMAPI transition, the old routine can still be used if applications are recompiled with <b>-DPMAPI_VERSION=2</b>.</p>
<p><b>pmPrintHighResStamp</b> is now deprecated and compile-time support for this routine name will be removed in a future release.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3) and <b>pmtimevalNow</b>(3).</p>
