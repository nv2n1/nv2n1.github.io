---
title: "plfill3(3)"
name: "plfill3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plfill3/"
description: "plfill3 – Draw filled polygon in 3D"
---

<p><b>plfill3</b> - Draw filled polygon in 3D</p> <h2>SYNOPSIS</h2>
<pre><code>plfill3(n, x, y, z)</code></pre><h2>DESCRIPTION</h2>
<p>Fills the 3D polygon defined by the <i>n</i> points in the <i>x</i>, <i>y</i>, and <i>z</i> vectors using the pattern defined by <b>plpsty</b>(3plplot) or <b>plpat</b>(3plplot). The routine will automatically close the polygon between the last and first vertices. If multiple closed polygons are passed in <i>x</i>, <i>y</i>, and <i>z</i> then <b>plfill3</b>(3plplot) will fill in between them.</p>
<p>Redacted form: General: <b>plfill3(x, y, z)</b></p>

<p>This function is used in example 15.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of vertices in polygon.</dd> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates of vertices.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates of vertices.</dd> 
<dt><i>z</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the z coordinates of vertices.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
