---
title: "plconfigtime(3)"
name: "plconfigtime"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plconfigtime/"
description: "plconfigtime – Configure the transformation between continuous and broken-down time for the current stream"
---

<p><b>plconfigtime</b> - Configure the transformation between continuous and broken-down time for the current stream</p> <h2>SYNOPSIS</h2>
<pre><code>plconfigtime(scale, offset1, offset2, ccontrol, ifbtime_offset, year, month, day, hour, min, sec)</code></pre><h2>DESCRIPTION</h2>
<p>Configure the transformation between continuous and broken-down time for the current stream. This transformation is used by both <b>plbtime</b>(3plplot) and <b>plctime</b>(3plplot).</p>
<p>Redacted form: General: <b>plconfigtime(scale, offset1, offset2, ccontrol, ifbtime_offset, year, month, day, hour, min, sec)</b></p>

<p>This function is used in example 29.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>scale</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The number of days per continuous time unit. As a special case, if <i>scale</i> is 0., then all other arguments are ignored, and the result (the default used by PLplot) is the equivalent of a call to plconfigtime(1./86400., 0., 0., 0x0, 1, 1970, 0, 1, 0, 0, 0.). That is, for this special case broken-down time is calculated with the proleptic Gregorian calendar with no leap seconds inserted, and the continuous time is defined as the number of seconds since the Unix epoch of 1970-01-01T00:00:00Z.</dd> 
<dt><i>offset1</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>If <i>ifbtime_offset</i> is true, the parameters <i>offset1</i> and <i>offset2</i> are completely ignored. Otherwise, the sum of these parameters (with units in days) specify the epoch of the continuous time relative to the MJD epoch corresponding to the Gregorian calendar date of 1858-11-17T00:00:00Z or JD = 2400000.5. Two PLFLT numbers are used to specify the origin to allow users (by specifying <i>offset1</i> as an integer that can be exactly represented by a floating-point variable and specifying <i>offset2</i> as a number in the range from 0. to 1) the chance to minimize the numerical errors of the continuous time representation.</dd> 
<dt><i>offset2</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>See documentation of <i>offset1</i>.</dd> 
<dt><i>ccontrol</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd><i>ccontrol</i> contains bits controlling the transformation. If the 0x1 bit is set, then the proleptic Julian calendar is used for broken-down time rather than the proleptic Gregorian calendar. If the 0x2 bit is set, then leap seconds that have been historically used to define UTC are inserted into the broken-down time. Other possibilities for additional control bits for ccontrol exist such as making the historical time corrections in the broken-down time corresponding to ET (ephemeris time) or making the (slightly non-constant) corrections from international atomic time (TAI) to what astronomers define as terrestrial time (TT). But those additional possibilities have not been implemented yet in the qsastime library (one of the PLplot utility libraries).</dd> 
<dt><i>ifbtime_offset</i> (<b>PLBOOL</b>(3plplot), input)</dt> 
<dd><i>ifbtime_offset</i> controls how the epoch of the continuous time scale is specified by the user. If <i>ifbtime_offset</i> is false, then <i>offset1</i> and <i>offset2</i> are used to specify the epoch, and the following broken-down time parameters are completely ignored. If <i>ifbtime_offset</i> is true, then <i>offset1</i> and <i>offset2</i> are completely ignored, and the following broken-down time parameters are used to specify the epoch.</dd> 
<dt><i>year</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Year of epoch.</dd> 
<dt><i>month</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Month of epoch in range from 0 (January) to 11 (December).</dd> 
<dt><i>day</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Day of epoch in range from 1 to 31.</dd> 
<dt><i>hour</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Hour of epoch in range from 0 to 23</dd> 
<dt><i>min</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Minute of epoch in range from 0 to 59.</dd> 
<dt><i>sec</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Second of epoch in range from 0. to 60.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
