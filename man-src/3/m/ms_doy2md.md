---
title: "ms_doy2md(3)"
name: "ms_doy2md"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_doy2md/"
description: "ms_doy2md – Convert between day of year and month and day of month"
---

<p>ms_doy2md – Convert between day of year and month and day of month</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  ms_doy2md ( int year, int jday, int *month, int *mday );
int  ms_md2doy ( int year, int month, int mday, int *jday );</code></pre><h2>DESCRIPTION</h2>
<p><b>ms_doy2md</b> calculates the <i>month</i> and day of month (<i>mday</i>) for a given <i>year</i> and day of year (<i>jday</i>).</p>
<p><b>ms_md2doy</b> calculates the day of year (<i>jday</i>) for a given <i>year</i>, <i>month</i> and day of month (<i>mday</i>).</p>
<p>For both routines the expected and resulting ranges for each value are:</p>

<pre>year  : 1900 - 2100
jday  : 1 - 366
month : 1 - 12
mday  : 1 - 31</pre>
<p>A day of year of 366 corresponds to the last day of a leap year.</p>
 <h2>RETURN VALUES</h2>
<p><b>ms_doy2md</b> returns 0 on success and -1 on error.</p>
<p><b>ms_md2doy</b> returns 0 on success and -1 on error.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
