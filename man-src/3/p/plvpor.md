---
title: "plvpor(3)"
name: "plvpor"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plvpor/"
description: "plvpor – Specify viewport using normalized subpage coordinates"
---

<p><b>plvpor</b> - Specify viewport using normalized subpage coordinates</p> <h2>SYNOPSIS</h2>
<pre><code>plvpor(xmin, xmax, ymin, ymax)</code></pre><h2>DESCRIPTION</h2>
<p>Device-independent routine for setting up the viewport. This defines the viewport in terms of normalized subpage coordinates which run from 0.0 to 1.0 (left to right and bottom to top) along each edge of the current subpage. Use the alternate routine <b>plsvpa</b>(3plplot) in order to create a viewport of a definite size.</p>
<p>Redacted form: <b>plvpor(xmin, xmax, ymin, ymax)</b></p>
<p>This function is used in examples 2, 6-8, 10, 11, 15, 16, 18, 21, 23, 24, 26, 27, and 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>xmin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The normalized subpage coordinate of the left-hand edge of the viewport.</dd> 
<dt><i>xmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The normalized subpage coordinate of the right-hand edge of the viewport.</dd> 
<dt><i>ymin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The normalized subpage coordinate of the bottom edge of the viewport.</dd> 
<dt><i>ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The normalized subpage coordinate of the top edge of the viewport.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
