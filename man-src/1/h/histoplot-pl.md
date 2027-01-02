---
title: "histoplot.pl(1)"
name: "histoplot-pl"
section: "1"
letter: "h"
url: "/docs/linux/man/1-histoplot-pl/"
description: "histoplot.pl – plots histograms"
---

<p>histoplot.pl -- plots histograms</p> <h2>SYNOPSIS</h2>
<pre><code>histoplot.pl [--title=&lt;title&gt;] [--opt=&lt;key=value,key=value...&gt;] [--echo] &lt;historam file&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--title</b> Sets an optional graph title. Default is histogram file name.</dt> 
 
<dt><b>--opt=&lt;key=val</b>[,&lt;key=val&gt;...]&gt; Sends additional &quot;set&quot; options to gnuplot. For example, say you want to force the x axis to [1:1000], you can use --opt=xrange=[1:1000]</dt> 
 
<dt><b>--cmd=&lt;cmd1</b>[;&lt;cmd2&gt;...]&gt; Sends extra arbitrary commands to gnuplot.</dt> 
 
<dt><b>--echo</b> Echos a copy of the commands sent to gnuplot.</dt> 
 
<dt><b>--rank</b> Sort words into rank</dt> 
 
<dt><b>--nopercent</b> Preserve raw frequency, not percent.</dt> 
 
<dt><b>--clean</b> Forces a remake of the gnuplot data file (good if you've switched to --nopercent)</dt> 
 
<dt><b>--font</b> Specify a font (and optional pointsize) to use in PNG</dt> 
 
<dt><b>--font</b> Just specify font size (and use bitstream vera as font)</dt> 
 
<dt><b>--scale</b> scale for default font family: tiny, small, mediu, large, or giant</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Draws histogram plots.</p>
