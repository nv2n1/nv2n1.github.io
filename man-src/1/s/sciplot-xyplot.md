---
title: "sciplot-xyplot(1)"
name: "sciplot-xyplot"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sciplot-xyplot/"
description: "SciPlot – plot x/y or polar data files"
---

<p>SciPlot – plot x/y or polar data files</p> <h2>DESCRIPTION</h2>
<p><b>sciplot-xyplot</b> reads one or more plot description files and opens an interactive GTK4 plot window for each. If no files are given, the plot description is read from standard input.</p>
<p>Each file may define multiple plot frames using the <b>Title</b> command. Plots may be Cartesian (x/y) or polar. The interactive window provides controls for toggling log axes, axis labels, the legend, and PostScript export.</p>
<p>The input file format is described in <i>SciPlotDemo.html</i>, installed in the documentation directory.</p> <h3>Usage:</h3>
<dl> 
 
<dd>sciplot-xyplot [OPTION???] [FILE...]</dd>
</dl>
<p>Plot x/y or polar data from FILE(s), or standard input if none given.</p> <h3>Help Options:</h3>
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
</dl> <h2>INPUT FORMAT</h2>
<p>Commands recognised in each input file:</p>

<dl> 
<dt><b>Title</b> [<i>title</i>]</dt> 
<dd>Start a new plot frame. If <i>title</i> is omitted the frame is untitled.  </dd> 
<dt><b>Xaxis</b> [<i>label</i>]</dt> 
<dd>Set the X-axis label.  </dd> 
<dt><b>Yaxis</b> [<i>label</i>]</dt> 
<dd>Set the Y-axis label.  </dd> 
<dt><b>Polar</b> [<b>rad</b>]</dt> 
<dd>Switch the current frame to polar mode. Angles are in degrees by default; use <b>rad</b> for radians.  </dd> 
<dt><b>Line</b> <i>legend-label</i></dt> 
<dd>Begin a new data series. Pairs of numbers follow, one per line, until the next command or end of file. The keyword <b>skip</b> on a line introduces a break in the line.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Plot data from a file:</dt> 
<dd><b>sciplot-xyplot data.txt</b>  </dd> 
<dt>Plot data from multiple files:</dt> 
<dd><b>sciplot-xyplot experiment1.txt experiment2.txt</b>  </dd> 
<dt>Plot data from standard input:</dt> 
<dd><b>echo 'Title=&quot;Test&quot;0ine=&quot;y=x&quot;0 10 20 3' | sciplot-xyplot</b></dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Rob McMullen. GTK4/Cairo port and Debian packaging by Barak A. Pearlmutter &lt;bap@debian.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>sciplot-realtime</b>(1)</p>
