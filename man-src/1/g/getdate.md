---
title: "getdate(1)"
name: "getdate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getdate/"
description: "getdate – AME"
---

<p>getdate – AME</p> <h2>SYNOPSIS</h2>
<pre><code>[-dv][-n dec][-f format] [ra dec sys] itype2otype [date and/or time]</code></pre><h2>DESCRIPTION</h2>
<p>Convert date and time between various formats</p>
<dl> 
 
<dd>[-dv][-n dec][-f format] itype2otype @file</dd> 
 
<dd>itype: nfd=ISOFITS fd=FITS, dt=yyyy.mmdd, hr=hh:mm:ss, deg=dd:mm:ss</dd> 
 
<dd>jd=Julian Date, mjd=Modified Julian Date hjd=Heliocentric Julian Date, mhjd=Modified HJD ep=epoch, epj=Julian epoch, epb=Besselian epoch lt=local time, ut=UT, ts=seconds since 1950-01-01 now=current time, ang=fractional degrees</dd> 
 
<dd>otype: fd=FITS, dt=yyyy.mmdd, jd=Julian Date, mjd=Modified Julian Date</dd> 
 
<dd>hjd=Heliocentric Julian Date, mhjd=Modified HJD hr=hh:mm:ss, deg=dd:mm:ss, ang=fractional degrees ep=epoch, epj=Julian epoch, epb=Besselian epoch ts=seconds since 1950-01-01, tsu=Unix sec, tsi=IRAF sec gst=Greenwich Sidereal Time, lst=Local Sidereal Time sec=fractional arcseconds</dd> 
 
<dd>@file: First one or two columns are in itype format ra dec sys: Need for Heliocentric conversions</dd>
</dl>
<p><b>-a</b>: Append date to input file, if there is one</p>
<p><b>-d</b>: Print date without time</p>
<p><b>-e</b>: Print output as ET/TDT/TT converting from UT</p>
<p><b>-f</b>: Format for output number (C printf)</p>
<p><b>-h</b> hours: Longitude in hours, west positive</p>
<p><b>-l</b> degrees: Longitude in degrees, west positive</p>
<p><b>-m</b>: Replace numeric month with English abbreviation</p>
<p><b>-n</b> num: Number of decimal places in sec, epoch, JD</p>
<p><b>-s</b> days: Number of days to subtract</p>
<p><b>-t</b>: Print time without date</p>
<p><b>-v</b>: Verbose</p>
