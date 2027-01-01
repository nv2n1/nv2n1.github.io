---
title: "plerry(3)"
name: "plerry"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plerry/"
description: "plerry – Draw error bars in the y direction"
---

<p><b>plerry</b> - Draw error bars in the y direction</p> <h2>SYNOPSIS</h2>
<pre><code>plerry(n, x, ymin, ymax)</code></pre><h2>DESCRIPTION</h2>
<p>Draws a set of <i>n</i> error bars in the y direction, the i'th error bar extending from <i>ymin</i>[i] to <i>ymax</i>[i] at x coordinate <i>x</i>[i]. The terminals of the error bars are of length equal to the minor tick length (settable using <b>plsmin</b>(3plplot)).</p>
<p>Redacted form: General: <b>plerry(x, ymin, ymax)</b></p>

<p>This function is used in example 29.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of error bars to draw.</dd> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates of the error bars.</dd> 
<dt><i>ymin</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates of the lower endpoints of the error bars.</dd> 
<dt><i>ymax</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates of the upper endpoints of the error bars.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
