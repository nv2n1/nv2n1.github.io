---
title: "latency-plot(1)"
name: "latency-plot"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latency-plot/"
description: "latency-plot – another way to view latency numbers"
---

<p>latency-plot – another way to view latency numbers</p> <h2>SYNOPSIS</h2>
<pre><code>latency-plot [-?|--help] [-H|--hal] [-b|--base nS] [-s|--servo nS] [-t|--time mS] [--relative] [--actual]</code></pre><h2>DESCRIPTION</h2>
<p><b>latency-plot</b> makes a strip chart recording for a base and a servo thread. It may be useful to see spikes in latency when other applications are started or used. Mainly superseded by latency-histogram.</p>
<p>LinuxCNC and HAL should not be running, stop with <i>halrun -U</i>.</p>
<p>More details: https://linuxcnc.org/docs/html/install/latency-test.html</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show options and exit.</dd> 
<dt><b>-H</b>, <b>--hal</b></dt> 
 
<dt><b>-b</b>, <b>--base</b> <b><i>nS</i></b></dt> 
<dd>base thread interval, default: 25000</dd> 
<dt><b>-s</b>, <b>--servo</b> <b><i>nS</i></b></dt> 
<dd>servo thread interval, default: 1000000</dd> 
<dt><b>-t</b>, <b>--time</b> <b><i>mS</i></b></dt> 
<dd>report interval, default: 1000, min: 100, max: 10000</dd> 
<dt><b>--relative</b></dt> 
<dd>relative clock time (default)</dd> 
<dt><b>--actual</b></dt> 
<dd>actual clock time</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>latency-histogram</b>(1), <b>latency-test</b>(1), <b>linuxcnc</b>(1)</p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at <i>/usr/share/doc/linuxcnc/</i>.</p> <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>This man page written by andypugh, as part of the LinuxCNC project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 andypugh. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
