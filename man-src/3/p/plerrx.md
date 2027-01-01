---
title: "plerrx(3)"
name: "plerrx"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plerrx/"
description: "plerrx – Draw error bars in x direction"
---

<p><b>plerrx</b> - Draw error bars in x direction</p> <h2>SYNOPSIS</h2>
<pre><code>plerrx(n, xmin, xmax, y)</code></pre><h2>DESCRIPTION</h2>
<p>Draws a set of <i>n</i> error bars in x direction, the i'th error bar extending from <i>xmin</i>[i] to <i>xmax</i>[i] at y coordinate <i>y</i>[i]. The terminals of the error bars are of length equal to the minor tick length (settable using <b>plsmin</b>(3plplot)).</p>
<p>Redacted form: General: <b>plerrx(xmin, ymax, y)</b></p>

<p>This function is used in example 29.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of error bars to draw.</dd> 
<dt><i>xmin</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates of the left-hand endpoints of the error bars.</dd> 
<dt><i>xmax</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates of the right-hand endpoints of the error bars.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates of the error bars.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
