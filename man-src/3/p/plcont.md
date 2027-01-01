---
title: "plcont(3)"
name: "plcont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plcont/"
description: "plcont – Contour plot"
---

<p><b>plcont</b> - Contour plot</p> <h2>SYNOPSIS</h2>
<pre><code>plcont(f, nx, ny, kx, lx, ky, ly, clevel, nlevel, pltr, pltr_data)</code></pre><h2>DESCRIPTION</h2>
<p>Draws a contour plot of the data in <i>f</i>[<i>nx</i>][<i>ny</i>], using the <i>nlevel</i> contour levels specified by <i>clevel</i>. Only the region of the matrix from <i>kx</i> to <i>lx</i> and from <i>ky</i> to <i>ly</i> is plotted out where all these index ranges are interpreted as one-based for historical reasons. A transformation routine pointed to by <i>pltr</i> with a generic pointer <i>pltr_data</i> for additional data required by the transformation routine is used to map indices within the matrix to the world coordinates.</p>
<p>Redacted form: <b>plcont(f, kx, lx, ky, ly, clevel, pltr, pltr_data)</b> where (see above discussion) the pltr, pltr_data callback arguments are sometimes replaced by a tr vector with 6 elements; xg and yg vectors; or xg and yg matrices.</p>
<p>This function is used in examples 9, 14, 16, and 22.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>f</i> (<b>PLFLT_MATRIX</b>(3plplot), input)</dt> 
<dd>A matrix containing data to be contoured.</dd> 
<dt><i>nx, ny</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The dimensions of the matrix <i>f</i>.</dd> 
<dt><i>kx, lx</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Range of x indices to consider where 0 &lt;= kx-1 &lt; lx-1 &lt; nx. Values of kx and lx are one-based rather than zero-based for historical backwards-compatibility reasons.</dd> 
<dt><i>ky, ly</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Range of y indices to consider where 0 &lt;= ky-1 &lt; ly-1 &lt; ny. Values of ky and ly are one-based rather than zero-based for historical backwards-compatibility reasons.</dd> 
<dt><i>clevel</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector specifying the levels at which to draw contours.</dd> 
<dt><i>nlevel</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of contour levels to draw.</dd> 
<dt><i>pltr</i> (<b>PLTRANSFORM_callback</b>(3plplot), input)</dt> 
<dd>A callback function that defines the transformation between the zero-based indices of the matrix <i>f</i> and the world coordinates.For the C case, transformation functions are provided in the PLplot library: <b>pltr0</b>(3plplot) for the identity mapping, and <b>pltr1</b>(3plplot) and <b>pltr2</b>(3plplot) for arbitrary mappings respectively defined by vectors and matrices. In addition, C callback routines for the transformation can be supplied by the user such as the mypltr function in examples/c/x09c.c which provides a general linear transformation between index coordinates and world coordinates.For languages other than C you should consult the PLplot documentation for the details concerning how <b>PLTRANSFORM_callback</b>(3plplot) arguments are interfaced. However, in general, a particular pattern of callback-associated arguments such as a tr vector with 6 elements; xg and yg vectors; or xg and yg matrices are respectively interfaced to a linear-transformation routine similar to the above mypltr function; <b>pltr1</b>(3plplot); and <b>pltr2</b>(3plplot). Furthermore, some of our more sophisticated bindings (see, e.g., the PLplot documentation) support native language callbacks for handling index to world-coordinate transformations. Examples of these various approaches are given in examples/&lt;language&gt;x09*, examples/&lt;language&gt;x16*, examples/&lt;language&gt;x20*, examples/&lt;language&gt;x21*, and examples/&lt;language&gt;x22*, for all our supported languages.</dd> 
<dt><i>pltr_data</i> (<b>PLPointer</b>(3plplot), input)</dt> 
<dd>Extra parameter to help pass information to <b>pltr0</b>(3plplot), <b>pltr1</b>(3plplot), <b>pltr2</b>(3plplot), or whatever callback routine that is externally supplied.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
