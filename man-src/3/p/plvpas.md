---
title: "plvpas(3)"
name: "plvpas"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plvpas/"
description: "plvpas – Specify viewport using coordinates and aspect ratio"
---

<p><b>plvpas</b> - Specify viewport using coordinates and aspect ratio</p> <h2>SYNOPSIS</h2>
<pre><code>plvpas(xmin, xmax, ymin, ymax, aspect)</code></pre><h2>DESCRIPTION</h2>
<p>Device-independent routine for setting up the viewport. The viewport is chosen to be the largest with the given aspect ratio that fits within the specified region (in terms of normalized subpage coordinates). This routine is functionally equivalent to <b>plvpor</b>(3plplot) when a ``natural'' aspect ratio (0.0) is chosen. Unlike <b>plvasp</b>(3plplot), this routine reserves no extra space at the edges for labels.</p>
<p>Redacted form: <b>plvpas(xmin, xmax, ymin, ymax, aspect)</b></p>
<p>This function is used in example 9.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>xmin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The normalized subpage coordinate of the left-hand edge of the viewport.</dd> 
<dt><i>xmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The normalized subpage coordinate of the right-hand edge of the viewport.</dd> 
<dt><i>ymin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The normalized subpage coordinate of the bottom edge of the viewport.</dd> 
<dt><i>ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The normalized subpage coordinate of the top edge of the viewport.</dd> 
<dt><i>aspect</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Ratio of length of y axis to length of x axis.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
