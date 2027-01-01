---
title: "plsvect(3)"
name: "plsvect"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsvect/"
description: "plsvect – Set arrow style for vector plots"
---

<p><b>plsvect</b> - Set arrow style for vector plots</p> <h2>SYNOPSIS</h2>
<pre><code>plsvect(arrowx, arrowy, npts, fill)</code></pre><h2>DESCRIPTION</h2>
<p>Set the style for the arrow used by <b>plvect</b>(3plplot) to plot vectors.</p>
<p>Redacted form: <b>plsvect(arrowx, arrowy, fill)</b></p>
<p>This function is used in example 22.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>arrowx, arrowy</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A pair of vectors containing the x and y points which make up the arrow. The arrow is plotted by joining these points to form a polygon. The scaling assumes that the x and y points in the arrow lie in the range -0.5 &lt;= x,y &lt;= 0.5. If both <i>arrowx</i> and <i>arrowy</i> are NULL then the arrow style will be reset to its default.</dd> 
<dt><i>npts</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of points in the vectors <i>arrowx</i> and <i>arrowy</i>.</dd> 
<dt><i>fill</i> (<b>PLBOOL</b>(3plplot), input)</dt> 
<dd>If <i>fill</i> is true then the arrow is closed, if <i>fill</i> is false then the arrow is open.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
