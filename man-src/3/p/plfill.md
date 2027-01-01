---
title: "plfill(3)"
name: "plfill"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plfill/"
description: "plfill – Draw filled polygon"
---

<p><b>plfill</b> - Draw filled polygon</p> <h2>SYNOPSIS</h2>
<pre><code>plfill(n, x, y)</code></pre><h2>DESCRIPTION</h2>
<p>Fills the polygon defined by the <i>n</i> points (<i>x</i>[i], <i>y</i>[i]) using the pattern defined by <b>plpsty</b>(3plplot) or <b>plpat</b>(3plplot). The default fill style is a solid fill. The routine will automatically close the polygon between the last and first vertices. If multiple closed polygons are passed in <i>x</i> and <i>y</i> then <b>plfill</b>(3plplot) will fill in between them.</p>
<p>Redacted form: <b>plfill(x,y)</b></p>
<p>This function is used in examples 12, 13, 15, 16, 21, 24, and 25.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of vertices in polygon.</dd> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the x coordinates of vertices.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the y coordinates of vertices.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
