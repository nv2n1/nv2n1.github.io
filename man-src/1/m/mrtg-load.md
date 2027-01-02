---
title: "mrtg-load(1)"
name: "mrtg-load"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrtg-load/"
description: "mrtg-load – Returns the current load or uptime data"
---

<p>mrtg-load – Returns the current load or uptime data</p> <h2>SYNOPSIS</h2>
<pre><code>mrtg-load ([-l 1|5|15] [-m multiplier])*2</code></pre><h2>DESCRIPTION</h2>
<p>mrtg-load returns the system load averages for the past 1, 5, or 15 minutes. The output is written in a form useful as input for the MRTG utility. Every parameter can be accepted twice and allow one to control the two values in the output.</p>
<dl> 
<dt><b>-l</b> 1|5|15</dt> 
<dd>Sets the system load average to display in the output. If none is set, only the 5 minutes average with be displyed in the second position.</dd> 
<dt><b>-m</b> <i>multiplier</i></dt> 
<dd>Sets the multiplier to be used in the output. For example, with a load of 1.2 and a multiplier of 100, the output load average would be 120. Note that the option order is important. If it is defined once, affect both output values. The default multiplier is 1.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Prints the 5-minute average of the system load, multiplied by 100.</p>

<p>mrtg-load -m 100</p>
<p>Prints the 1-minute and 15-minute averages of the system load. The firs one multiplied by 10, the second one by 100.</p>

<p>mrtg-load -l 1 -m 10 -l 15 -m 100</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mrtg/">mrtg</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Randolph Chung &lt;tausq@debian.org&gt; is the original writer of mrtgutils.</p> <h2>HISTORY</h2>
<p>This document first appeared with mrtgutils-0.1</p>
