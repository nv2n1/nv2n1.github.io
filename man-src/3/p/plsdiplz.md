---
title: "plsdiplz(3)"
name: "plsdiplz"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsdiplz/"
description: "plsdiplz – Set parameters incrementally (zoom mode) that define current plot-space window"
---

<p><b>plsdiplz</b> - Set parameters incrementally (zoom mode) that define current plot-space window</p> <h2>SYNOPSIS</h2>
<pre><code>plsdiplz(xmin, ymin, xmax, ymax)</code></pre><h2>DESCRIPTION</h2>
<p>Set relative minima and maxima incrementally (zoom mode) that define the current plot-space window. This function has the same effect as <b>plsdiplt</b>(3plplot) if that function has not been previously called. Otherwise, this function implements zoom mode using the transformation min_used = old_min + old_length*min and max_used = old_min + old_length*max for each axis. For example, if min = 0.05 and max = 0.95 for each axis, repeated calls to <b>plsdiplz</b>(3plplot) will zoom in by 10 per cent for each call.</p>
<p>Redacted form: <b>plsdiplz(xmin, ymin, xmax, ymax)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>xmin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Relative (incremental) minimum in x.</dd> 
<dt><i>ymin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Relative (incremental) minimum in y.</dd> 
<dt><i>xmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Relative (incremental) maximum in x.</dd> 
<dt><i>ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Relative (incremental) maximum in y.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
