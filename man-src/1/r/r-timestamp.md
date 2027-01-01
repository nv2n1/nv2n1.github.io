---
title: "r.timestamp(1)"
name: "r-timestamp"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-timestamp/"
description: "r.timestamp – Modifies a timestamp for a raster map. Print/add/remove a timestamp for a raster map."
---

<p><i></i><b>r.timestamp</b> - Modifies a timestamp for a raster map. <br/> Print/add/remove a timestamp for a raster map.</p> <h2>KEYWORDS</h2>
<p>raster, metadata, timestamp, time</p> <h2>SYNOPSIS</h2>
<p>r.timestamp r.timestamp --help r.timestamp map=name [date=timestamp] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map</dd> 
<dt><b>date</b>=<i>timestamp</i></dt> 
<dd>Datetime, datetime1/datetime2, or ’none’ to remove <br/> Format: ’15 jan 1994’ (absolute) or ’2 years’ (relative)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.timestamp</i> has two modes of operation. If no <b>date</b> argument is supplied, then the current timestamp for the raster map is printed. If a date argument is specified, then the timestamp for the raster map is set to the specified date(s). See examples below.</p> <h2>NOTES</h2>
<p>Strings containing spaces should be quoted. For specifying a range of time, the two timestamps should be separated by a forward slash. To remove the timestamp from a raster map, use <b>date=none</b>.</p> <h2>TIMESTAMP FORMAT</h2>
<p>The timestamp values must use the format as described in the <i>GRASS</i> <i>Datetime Library</i>. The source tree for this library should have a description of the format. For convenience, the formats are reproduced here:</p>
<p>There are two types of datetime values:</p> <ul> <li><i>absolute</i> and</li> <li><i>relative</i>.</li>
</ul><p>Absolute values specify exact dates and/or times. Relative values specify a span of time.</p><h3>Absolute</h3>
<p>The general format for absolute values is: <br/>
</p>
<pre>  day month year [bc] hour:minute:seconds timezone
         day is 1-31
         month is jan,feb,...,dec
         year is 4 digit year
         [bc] if present, indicates dates is BC
         hour is 0-23 (24 hour clock)
         minute is 0-59
         second is 0-59.9999 (fractions of second allowed)
         timezone is +hhmm or -hhmm (eg, -0600)
</pre>
<p>Some parts can be missing, for example <br/>
</p>
<pre>         1994 [bc]
         Jan 1994 [bc]
         15 jan 1000 [bc]
         15 jan 1994 [bc] 10 [+0000]
         15 jan 1994 [bc] 10:00 [+0100]
         15 jan 1994 [bc] 10:00:23.34 [-0500]
</pre> <h3>Relative</h3>
<p>There are two types of relative datetime values, year-month and day-second. The formats are: <br/>
</p>
<pre>         [-] # years # months
         [-] # days # hours # minutes # seconds
</pre>
<p>The words years, months, days, hours, minutes, seconds are literal words, and the # are the numeric values. Examples: <br/>
</p>
<pre>         2 years
         5 months
         2 years 5 months
         100 days
         15 hours 25 minutes 35.34 seconds
         100 days 25 minutes
         1000 hours 35.34 seconds
</pre>
<p>The following are <i>illegal</i> because it mixes year-month and day-second (because the number of days in a month or in a year vary): <br/>
</p>
<pre>         3 months 15 days
         3 years 10 days
</pre> <h2>EXAMPLES</h2>
<p>Prints the timestamp for the &quot;soils&quot; raster map. If there is no timestamp for &quot;soils&quot;, nothing is printed. If there is a timestamp, one or two time strings are printed, depending on if the timestamp for the map consists of a single date or two dates (ie start and end dates). <br/>
</p>
<pre>r.timestamp map=soils
</pre>
<p>Sets the timestamp for &quot;soils&quot; to the single date &quot;15 sep 1987&quot;. <br/>
</p>
<pre>r.timestamp map=soils date=’15 sep 1987’
</pre>
<p>Sets the timestamp for &quot;soils&quot; to have the start date &quot;15 sep 1987&quot; and the end date &quot;20 feb 1988&quot;. <br/>
</p>
<pre>r.timestamp map=soils date=’15 sep 1987/20 feb 1988’
</pre>
<p>Sets the timestamp for &quot;soils&quot; to have the start date &quot;18 feb 2005 10:30:00&quot; and the end date &quot;20 jul 2007 20:30:00&quot;. <br/>
</p>
<pre>r.timestamp map=soils date=’18 feb 2005 10:30:00/20 jul 2007 20:30:00’
</pre>
<p>Removes the timestamp for the &quot;soils&quot; raster map. <br/>
</p>
<pre>r.timestamp map=soils date=none
</pre> <h2>KNOWN ISSUES</h2>
<p>Spaces in the timestamp value are required.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.info,</i> <i>r3.timestamp,</i> <i>v.timestamp</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.timestamp source code (history)</p>
<p>Latest change: Friday Mar 07 07:39:48 2025 in commit: e1e37d87e78212dfcf4c97aaf32c54042adbd2b0</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
