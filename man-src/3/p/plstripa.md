---
title: "plstripa(3)"
name: "plstripa"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plstripa/"
description: "plstripa – Add a point to a strip chart"
---

<p><b>plstripa</b> - Add a point to a strip chart</p> <h2>SYNOPSIS</h2>
<pre><code>plstripa(id, pen, x, y)</code></pre><h2>DESCRIPTION</h2>
<p>Add a point to a given pen of a given strip chart. There is no need for all pens to have the same number of points or to be equally sampled in the x coordinate. Allocates memory and rescales as necessary.</p>
<p>Redacted form: <b>plstripa(id, pen, x, y)</b></p>
<p>This function is used in example 17.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>id</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Identification number of the strip chart (set up in <b>plstripc</b>(3plplot)).</dd> 
<dt><i>pen</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Pen number (ranges from 0 to 3).</dd> 
<dt><i>x</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>X coordinate of point to plot.</dd> 
<dt><i>y</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Y coordinate of point to plot.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
