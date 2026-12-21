---
title: "tzselect(8)"
name: "tzselect"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tzselect/"
description: "tzselect – select a timezone"
---

<p>tzselect – select a timezone</p> <h2>SYNOPSIS</h2>
<pre><code>tzselect [ -c coord ] [ -n
    limit ] [ --help ] [ --version ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tzselect</b> program asks the user for information about the current location, and outputs the resulting timezone to standard output. The output is suitable as a value for the TZ environment variable.</p>
<p>All interaction with the user is done via standard input and standard error.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>coord</i></dt> 
<dd>Instead of asking for continent and then country and then city, ask for selection from time zones whose largest cities are closest to the location with geographical coordinates <i>coord.</i> Use ISO 6709 notation for <i>coord,</i> that is, a latitude immediately followed by a longitude. The latitude and longitude should be signed integers followed by an optional decimal point and fraction: positive numbers represent north and east, negative south and west. Latitudes with two and longitudes with three integer digits are treated as degrees; latitudes with four or six and longitudes with five or seven integer digits are treated as <i>DDMM, DDDMM, DDMMSS,</i> or <i>DDDMMSS</i> representing <i>DD</i> or <i>DDD</i> degrees, <i>MM</i> minutes, and zero or <i>SS</i> seconds, with any trailing fractions represent fractional minutes or (if <i>SS</i> is present) seconds. The decimal point is that of the current locale. For example, in the (default) C locale, <b>-c +40.689-074.045</b> specifies 40.689 degrees N, 74.045 degrees W, <b>-c +4041.4-07402.7</b> specifies 40 degrees 41.4 minutes N, 74 degrees 2.7 minutes W, and <b>-c +404121-0740240</b> specifies 40 degrees 41 minutes 21 seconds N, 74 degrees 2 minutes 40 seconds W. If <i>coord</i> is not one of the documented forms, the resulting behavior is unspecified.</dd> 
<dt><b>-n </b><i>limit</i></dt> 
<dd>When <b>-c</b> is used, display the closest <i>limit</i> locations (default 10).</dd> 
<dt><b>--help</b></dt> 
<dd>Output help information and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>AWK</b></dt> 
<dd>Name of a POSIX-compliant <b>awk</b> program (default: <b>awk</b>).</dd> 
<dt><b>TZDIR</b></dt> 
<dd>Name of the directory containing timezone data files (default: <b>/usr/share/zoneinfo</b>).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>TZDIR</i><b>/iso3166.tab</b></dt> 
<dd>Table of ISO 3166 2-letter country codes and country names.</dd> 
<dt><i>TZDIR</i><b>/zone1970.tab</b></dt> 
<dd>Table of country codes, latitude and longitude, timezones, and descriptive comments.</dd> 
<dt><i>TZDIR</i><b>/</b><i>TZ</i></dt> 
<dd>Timezone data file for timezone <i>TZ</i>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is zero if a timezone was successfully obtained from the user, nonzero otherwise.</p> <h2>SEE ALSO</h2>
<p>newctime(3), <a href="/docs/linux/man/5-tzfile/">tzfile</a>(5), <a href="/docs/linux/man/8-zdump/">zdump</a>(8), <a href="/docs/linux/man/8-zic/">zic</a>(8)</p> <h2>NOTES</h2>
<p>Applications should not assume that <b>tzselect</b>'s output matches the user's political preferences.</p>
