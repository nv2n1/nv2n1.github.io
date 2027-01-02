---
title: "moonphases(1)"
name: "moonphases"
section: "1"
letter: "m"
url: "/docs/linux/man/1-moonphases/"
description: "moonphases – display moon phases for a given period"
---

<p>moonphases – display moon phases for a given period</p> <h2>SYNOPSIS</h2>
<pre><code>moonphases [ start [ end ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>moonphases</b> is a small program that displays the various moon phases (<b>new</b>, <b>first</b>, <b>full</b>, <b>third</b>, specifically) for the given period, delimited by <i>start</i> and <i>end</i>.</p>
<p>Dates are parsed by pyEphem as ISO-8601-like timestamps (<b>YYYY-MM-DD</b> <b>HH:MM:SS</b>), in the UTC timezone. Dates are shown in the local timezone, use the <b>TZ</b> environment variable to change.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>start</b></dt> 
<dd>start date, default <b>now</b>.</dd> 
<dt><b>end</b></dt> 
<dd>end date, default <b>next 30 days</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>moonphases</b></dt> 
<dd> <p>Displays the next 30 days.</p>  <pre>  $ moonphases
  2018-12-07 02:20:21 new
  2018-12-15 06:49:15 first
  2018-12-22 12:48:35 full
  2018-12-29 04:34:18 third</pre> </dd> 
<dt><b>moonphases 2018-12-01</b></dt> 
<dd>Moon phases for december 2018, same as above.  </dd> 
<dt><b>moonphases 2019 2020</b></dt> 
<dd>Moon phases for all of 2019.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TZ</b></dt> 
<dd>Default timezone.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tzselect/">tzselect</a></b>(8) <b><a href="/docs/linux/man/5-tzfile/">tzfile</a></b>(5) <b>undertime</b>(1)</p>
