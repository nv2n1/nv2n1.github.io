---
title: "plwind(3)"
name: "plwind"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plwind/"
description: "plwind – Specify window"
---

<p><b>plwind</b> - Specify window</p> <h2>SYNOPSIS</h2>
<pre><code>plwind(xmin, xmax, ymin, ymax)</code></pre><h2>DESCRIPTION</h2>
<p>Specify the window, i.e., the world coordinates of the edges of the viewport.</p>
<p>Redacted form: <b>plwind(xmin, xmax, ymin, ymax)</b></p>
<p>This function is used in examples 1, 2, 4, 6-12, 14-16, 18, 21, 23-27, 29, and 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>xmin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The world x coordinate of the left-hand edge of the viewport.</dd> 
<dt><i>xmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The world x coordinate of the right-hand edge of the viewport.</dd> 
<dt><i>ymin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The world y coordinate of the bottom edge of the viewport.</dd> 
<dt><i>ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The world y coordinate of the top edge of the viewport.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
