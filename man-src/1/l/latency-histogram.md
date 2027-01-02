---
title: "latency-histogram(1)"
name: "latency-histogram"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latency-histogram/"
description: "latency-histogram – plot a histogram of machine latency"
---

<p>latency-histogram – plot a histogram of machine latency</p> <h2>SYNOPSIS</h2>
<pre><code>latency-histogram [-?|--help] [--base ns] [--servo ns] [--bbinsize ns] [--sbinsize ns] [--bbins ns] [--sbins ns] [--logscale 0|1] [--text note] [--show] [--nobase] [--verbose] [--nox]</code></pre><h2>DESCRIPTION</h2>
<p>The latency test is important when configuring a LinuxCNC system. An adjunct to the standard latency-test latency-histogram plots the distribution of latency. This can be useful to get a feel for how frequent the high latency excursions are.</p>
<p>LinuxCNC and HAL should not be running, stop with <i>halrun -U</i>. Large number of bins and/or small binsizes will slow updates. For single thread, specify <b>--nobase</b> (and options for servo thread). Measured latencies outside of the +/- bin range are reported with special end bars. Use <b>--show</b> to show count for the off-chart [pos|neg] pin.</p>
<p>More details: https://linuxcnc.org/docs/html/install/latency-test.html</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show options and exit.</dd> 
<dt><b>--base</b><i> ns</i></dt> 
<dd>base thread interval, default: 25000, min: 5000</dd> 
<dt><b>--servo</b><i> ns</i></dt> 
<dd>servo thread interval, default: 1000000, min: 25000</dd> 
<dt><b>--bbinsize</b><i> ns</i></dt> 
<dd>base bin size, default: 100</dd> 
<dt><b>--sbinsize</b><i> ns</i></dt> 
<dd>servo bin size, default: 100</dd> 
<dt><b>--bbins</b><i> ns</i></dt> 
<dd>base bins, default: 200</dd> 
<dt><b>--sbins</b><i> ns</i></dt> 
<dd>servo bins, default: 200</dd> 
<dt><b>--logscale</b><i> 0|1</i></dt> 
<dd>y axis log scale, default: 1</dd> 
<dt><b>--text</b><i> note</i></dt> 
<dd>additional note, default: &quot;&quot;</dd> 
<dt><b>--show</b></dt> 
<dd>show count of undisplayed bins</dd> 
<dt><b>--nobase</b></dt> 
<dd>servo thread only</dd> 
<dt><b>--verbose</b></dt> 
<dd>progress and debug</dd> 
<dt><b>--nox</b></dt> 
<dd>no GUI, display elapsed, min, max, sdev for each thread</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>latency-plot</b>(1), <b>latency-test</b>(1), <b>linuxcnc</b>(1)</p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at <i>/usr/share/doc/linuxcnc/</i>.</p> <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>This man page written by andypugh, as part of the LinuxCNC project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 andypugh. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
