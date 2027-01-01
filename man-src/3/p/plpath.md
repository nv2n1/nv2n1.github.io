---
title: "plpath(3)"
name: "plpath"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plpath/"
description: "plpath – Draw a line between two points, accounting for coordinate transforms"
---

<p><b>plpath</b> - Draw a line between two points, accounting for coordinate transforms</p> <h2>SYNOPSIS</h2>
<pre><code>plpath(n, x1, y1, x2, y2)</code></pre><h2>DESCRIPTION</h2>
<p>Joins the point (<i>x1</i>, <i>y1</i>) to (<i>x2</i>, <i>y2</i>) . If a global coordinate transform is defined then the line is broken in to <i>n</i> segments to approximate the path. If no transform is defined then this simply acts like a call to <b>pljoin</b>(3plplot).</p>
<p>Redacted form: <b>plpath(n,x1,y1,x2,y2)</b></p>
<p>This function is used in example 22.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>number of points to use to approximate the path.</dd> 
<dt><i>x1</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>x coordinate of first point.</dd> 
<dt><i>y1</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>y coordinate of first point.</dd> 
<dt><i>x2</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>x coordinate of second point.</dd> 
<dt><i>y2</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>y coordinate of second point.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
