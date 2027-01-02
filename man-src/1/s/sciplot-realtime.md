---
title: "sciplot-realtime(1)"
name: "sciplot-realtime"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sciplot-realtime/"
description: "SciPlot – real-time SciPlot demonstration"
---

<p>SciPlot – real-time SciPlot demonstration</p> <h2>DESCRIPTION</h2>
<p><b>sciplot-realtime</b> reads whitespace- or comma-separated numeric data from standard input and updates the plot as each line arrives.</p>
 <h3>Input format</h3>
<p>One sample per line; lines beginning with <b>#</b> are ignored.</p>

<dl> 
<dt>One column per line (<i>y</i>)</dt> 
<dd>The value is plotted on the Y axis; X auto-increments from 0.  </dd> 
<dt>Two columns per line (<i>x y</i>)</dt> 
<dd>The first column is the X value, the second the Y value.  </dd> 
<dt>N columns per line (<i>x y1 y2 ...</i>)</dt> 
<dd>The first column is X; each remaining column is a separate Y series. <p>The number of series is fixed by the first data line; subsequent lines with fewer columns leave the remaining series unchanged for that sample.</p> <p>When standard input reaches EOF the plot window remains open for interactive use (axis toggles, PostScript export, etc.).</p> </dd>
</dl> <h3>Usage:</h3>
<dl> 
 
<dd>sciplot-realtime [OPTION???]</dd>
</dl>
<p>Read whitespace-separated numeric data from standard input and plot each sample as it arrives. One column: y (x auto-increments); two or more columns: x y1 [y2 ...]. Lines starting with '#' are ignored.</p> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-gapplication</b></dt> 
<dd>Show GApplication options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version information and exit</dd> 
<dt><b>-t</b>, <b>--title</b>=<i>TEXT</i></dt> 
<dd>Plot title (default: &quot;Real-time Data&quot;)</dd> 
<dt><b>-x</b>, <b>--xlabel</b>=<i>TEXT</i></dt> 
<dd>X axis label</dd> 
<dt><b>-y</b>, <b>--ylabel</b>=<i>TEXT</i></dt> 
<dd>Y axis label</dd> 
<dt><b>-l</b>, <b>--legend</b>=<i>NAME</i>,...</dt> 
<dd>Comma-separated series names</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Plot a single signal from a sensor:</dt> 
<dd><b>sensor-tool | sciplot-realtime --ylabel Temperature (C)</b>  </dd> 
<dt>Plot multiple signals with named series:</dt> 
<dd><b>multi-sensor | sciplot-realtime --legend ch1,ch2,ch3 --xlabel Sample</b>  </dd> 
<dt>Plot from a file (non-interactive preview):</dt> 
<dd><b>sciplot-realtime &lt; data.txt</b>  </dd> 
<dt>Plot the output of ping round-trip times:</dt> 
<dd><b>ping host | awk '/time=/{gsub(/.*time=/,&quot;&quot;); gsub(/ .*/,&quot;&quot;); print}' | sciplot-realtime --ylabel RTT (ms) --xlabel Packet</b></dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Rob McMullen. GTK4/Cairo port and rewrite by Barak A. Pearlmutter &lt;bap@debian.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>sciplot-xyplot</b>(1)</p>
