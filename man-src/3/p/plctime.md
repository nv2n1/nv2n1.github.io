---
title: "plctime(3)"
name: "plctime"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plctime/"
description: "plctime – Calculate continuous time from broken-down time for the current stream"
---

<p><b>plctime</b> - Calculate continuous time from broken-down time for the current stream</p> <h2>SYNOPSIS</h2>
<pre><code>plctime(year, month, day, hour, min, sec, ctime)</code></pre><h2>DESCRIPTION</h2>
<p>Calculate continuous time, <i>ctime</i>, from broken-down time for the current stream. The broken-down time is specified by the following parameters: <i>year</i>, <i>month</i>, <i>day</i>, <i>hour</i>, <i>min</i>, and <i>sec</i>. This function is the inverse of <b>plbtime</b>(3plplot).</p>
<p>The PLplot definition of broken-down time is a calendar time that completely ignores all time zone offsets, i.e., it is the user's responsibility to apply those offsets (if so desired) before using the PLplot time API. By default broken-down time is defined using the proleptic Gregorian calendar without the insertion of leap seconds and continuous time is defined as the number of seconds since the Unix epoch of 1970-01-01T00:00:00Z. However, other definitions of broken-down and continuous time are possible, see <b>plconfigtime</b>(3plplot) which specifies that transformation for the current stream.</p>
<p>Redacted form: General: <b>plctime(year, month, day, hour, min, sec, ctime)</b></p>

<p>This function is used in example 29.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>year</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Input year.</dd> 
<dt><i>month</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Input month in range from 0 (January) to 11 (December).</dd> 
<dt><i>day</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Input day in range from 1 to 31.</dd> 
<dt><i>hour</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Input hour in range from 0 to 23</dd> 
<dt><i>min</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Input minute in range from 0 to 59.</dd> 
<dt><i>sec</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Input second in range from 0. to 60.</dd> 
<dt><i>ctime</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the continuous time calculated from the broken-down time specified by the previous parameters.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
