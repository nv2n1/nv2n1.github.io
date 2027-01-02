---
title: "mrtg-uptime(1)"
name: "mrtg-uptime"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrtg-uptime/"
description: "mrtg-uptime – Returns uptime and idle data from /proc/uptime"
---

<p>mrtg-uptime – Returns uptime and idle data from /proc/uptime</p> <h2>SYNOPSIS</h2>
<pre><code>mrtg-uptime ([-t sys|idle] [-m multiplier] [-u s|m|h|d])*2 [-c #cores]</code></pre><h2>DESCRIPTION</h2>
<p>mrtg-uptime returns the information from /proc/uptime. The output is written in a form useful as input for the MRTG utility. Every parameter can be accepted twice and allow one to control the two values in the output, with the exception of <b>-c</b> that only affects idle uptime.</p>
<dl> 
<dt><b>-t</b> sys|idle</dt> 
<dd>Sets the uptime parameter in the output. If just one is set, the other one will be zero. The parameter <b>sys</b> refers to the time the system has been up. The parameter <b>idle</b> refers to the time the machine has spent idle.</dd> 
<dt><b>-m</b> <i>multiplier</i></dt> 
<dd>Sets the multiplier to be used in the output. For example, if the value is 280936.41 and a multiplier of 100, the output would be 28093641. If it is defined once, affect both output values. The default multiplier is 1.</dd> 
<dt><b>-u</b> s|m|h|d</dt> 
<dd>Sets the unit of the parameter. It can be expressed in (s)econds, (m)inutes, (h)ours, or (d)ays. If it is defined once, affect both output values. The default is seconds.</dd> 
<dt><b>-c</b> <i>#cores</i></dt> 
<dd>Because the idle uptime measures the cumulative time each processor, ignoring the amount of cores, the resulting value is the sum of how much time each core has spent idle. This parameter divides the value by <i>#cores</i> (an integer) to get the average idle time per core. Default is 1.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Prints the average idle uptime of a core in a dual-core and the system uptime, both in minutes.</p>

<p>mrtg-uptime -t idle -t sys -u m -c 2</p>
<p>Prints the uptime in hours and in seconds.</p>

<p>mrtg-uptime -t sys -u h -t sys -u s</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mrtg/">mrtg</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Randolph Chung &lt;tausq@debian.org&gt; is the original writer of mrtgutils.</p>
<p>Luciano Bello &lt;luciano@debian.org&gt; wrote mrtg-uptime and this manpage.</p> <h2>HISTORY</h2>
<p>This document first appeared with mrtgutils-0.8.2</p>
