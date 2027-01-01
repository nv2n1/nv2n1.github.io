---
title: "plbtime(3)"
name: "plbtime"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plbtime/"
description: "plbtime – Calculate broken-down time from continuous time for the current stream"
---

<p><b>plbtime</b> - Calculate broken-down time from continuous time for the current stream</p> <h2>SYNOPSIS</h2>
<pre><code>plbtime(year, month, day, hour, min, sec, ctime)</code></pre><h2>DESCRIPTION</h2>
<p>Calculate broken-down time; <i>year</i>, <i>month</i>, <i>day</i>, <i>hour</i>, <i>min</i>, <i>sec</i>; from continuous time, <i>ctime</i> for the current stream. This function is the inverse of <b>plctime</b>(3plplot).</p>
<p>The PLplot definition of broken-down time is a calendar time that completely ignores all time zone offsets, i.e., it is the user's responsibility to apply those offsets (if so desired) before using the PLplot time API. By default broken-down time is defined using the proleptic Gregorian calendar without the insertion of leap seconds and continuous time is defined as the number of seconds since the Unix epoch of 1970-01-01T00:00:00Z. However, other definitions of broken-down and continuous time are possible, see <b>plconfigtime</b>(3plplot).</p>
<p>Redacted form: General: <b>plbtime(year, month, day, hour, min, sec, ctime)</b></p>

<p>This function is used in example 29.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>year</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of years with positive values corresponding to CE (i.e., 1 = 1 CE, etc.) and non-negative values corresponding to BCE (e.g., 0 = 1 BCE, -1 = 2 BCE, etc.)</dd> 
<dt><i>month</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of month within the year in the range from 0 (January) to 11 (December).</dd> 
<dt><i>day</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of day within the month in the range from 1 to 31.</dd> 
<dt><i>hour</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of hour within the day in the range from 0 to 23.</dd> 
<dt><i>min</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of minute within the hour in the range from 0 to 59</dd> 
<dt><i>sec</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of second within the minute in range from 0. to 60.</dd> 
<dt><i>ctime</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Continuous time from which the broken-down time is calculated.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
