---
title: "plsdiplt(3)"
name: "plsdiplt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsdiplt/"
description: "plsdiplt – Set parameters that define current plot-space window"
---

<p><b>plsdiplt</b> - Set parameters that define current plot-space window</p> <h2>SYNOPSIS</h2>
<pre><code>plsdiplt(xmin, ymin, xmax, ymax)</code></pre><h2>DESCRIPTION</h2>
<p>Set relative minima and maxima that define the current plot-space window. If <b>plsdiplt</b>(3plplot) is not called the default values of <i>xmin</i>, <i>ymin</i>, <i>xmax</i>, and <i>ymax</i> are 0., 0., 1., and 1.</p>
<p>Redacted form: <b>plsdiplt(xmin, ymin, xmax, ymax)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>xmin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Relative minimum in x.</dd> 
<dt><i>ymin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Relative minimum in y.</dd> 
<dt><i>xmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Relative maximum in x.</dd> 
<dt><i>ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Relative maximum in y.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
