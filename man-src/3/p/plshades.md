---
title: "plshades(3)"
name: "plshades"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plshades/"
description: "plshades – Shade regions on the basis of value"
---

<p><b>plshades</b> - Shade regions on the basis of value</p> <h2>SYNOPSIS</h2>
<pre><code>plshades(a, nx, ny, defined, xmin, xmax, ymin, ymax, clevel, nlevel, fill_width, cont_color, cont_width, fill, rectangular, pltr, pltr_data)</code></pre><h2>DESCRIPTION</h2>
<p>Shade regions on the basis of value. This is the high-level routine for making continuous color shaded plots with cmap1 while <b>plshade</b>(3plplot) should be used to plot individual shaded regions using either cmap0 or cmap1. examples/;&lt;language&gt;/x16* shows how to use <b>plshades</b>(3plplot) for each of our supported languages.</p>
<p>Redacted form: General: <b>plshades(a, defined, xmin, xmax, ymin, ymax, clevel, fill_width, cont_color, cont_width, fill, rectangular, pltr, pltr_data)</b></p>

<p>This function is used in examples 16, 21, and 22.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>a</i> (<b>PLFLT_MATRIX</b>(3plplot), input)</dt> 
<dd>A matrix containing function values to plot. Should have dimensions of <i>nx</i> by <i>ny</i>.</dd> 
<dt><i>nx</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>First dimension of matrix &quot;a&quot;.</dd> 
<dt><i>ny</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Second dimension of matrix &quot;a&quot;.</dd> 
<dt><i>defined</i> (<b>PLDEFINED_callback</b>(3plplot), input)</dt> 
<dd>Callback function specifying the region that should be plotted in the shade plot. This function accepts x and y coordinates as input arguments and must return 1 if the point is to be included in the shade plot and 0 otherwise. If you want to plot the entire shade plot (the usual case), this argument should be set to NULL.</dd> 
<dt><i>xmin, xmax, ymin, ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>See the discussion of <i>pltr</i> below for how these arguments are used (only for the special case when the callback function <i>pltr</i> is not supplied).</dd> 
<dt><i>clevel</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the data levels corresponding to the edges of each shaded region that will be plotted by this function. To work properly the levels should be monotonic.</dd> 
<dt><i>nlevel</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of shades plus 1 (i.e., the number of shade edge values in <i>clevel</i>).</dd> 
<dt><i>fill_width</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Defines the line width used by the fill pattern.</dd> 
<dt><i>cont_color</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Defines cmap0 pen color used for contours defining edges of shaded regions. The pen color is only temporary set for the contour drawing. Set this value to zero or less if no shade edge contours are wanted.</dd> 
<dt><i>cont_width</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Defines line width used for contours defining edges of shaded regions. This value may not be honored by all drivers. The pen width is only temporary set for the contour drawing. Set this value to zero or less if no shade edge contours are wanted.</dd> 
<dt><i>fill</i> (<b>PLFILL_callback</b>(3plplot), input)</dt> 
<dd>Callback routine used to fill the region. Use <b>plfill</b>(3plplot) for this purpose.</dd> 
<dt><i>rectangular</i> (<b>PLBOOL</b>(3plplot), input)</dt> 
<dd>Set <i>rectangular</i> to true if rectangles map to rectangles after coordinate transformation with <i>pltrl</i>. Otherwise, set <i>rectangular</i> to false. If <i>rectangular</i> is set to true, plshade tries to save time by filling large rectangles. This optimization fails if the coordinate transformation distorts the shape of rectangles. For example a plot in polar coordinates has to have <i>rectangular</i> set to false.</dd> 
<dt><i>pltr</i> (<b>PLTRANSFORM_callback</b>(3plplot), input)</dt> 
<dd>A callback function that defines the transformation between the zero-based indices of the matrix <i>a</i> and world coordinates. If <i>pltr</i> is not supplied (e.g., is set to NULL in the C case), then the x indices of <i>a</i> are mapped to the range <i>xmin</i> through <i>xmax</i> and the y indices of <i>a</i> are mapped to the range <i>ymin</i> through <i>ymax</i>.For the C case, transformation functions are provided in the PLplot library: <b>pltr0</b>(3plplot) for the identity mapping, and <b>pltr1</b>(3plplot) and <b>pltr2</b>(3plplot) for arbitrary mappings respectively defined by vectors and matrices. In addition, C callback routines for the transformation can be supplied by the user such as the mypltr function in examples/c/x09c.c which provides a general linear transformation between index coordinates and world coordinates.For languages other than C you should consult the PLplot documentation for the details concerning how <b>PLTRANSFORM_callback</b>(3plplot) arguments are interfaced. However, in general, a particular pattern of callback-associated arguments such as a tr vector with 6 elements; xg and yg vectors; or xg and yg matrices are respectively interfaced to a linear-transformation routine similar to the above mypltr function; <b>pltr1</b>(3plplot); and <b>pltr2</b>(3plplot). Furthermore, some of our more sophisticated bindings (see, e.g., the PLplot documentation) support native language callbacks for handling index to world-coordinate transformations. Examples of these various approaches are given in examples/&lt;language&gt;x09*, examples/&lt;language&gt;x16*, examples/&lt;language&gt;x20*, examples/&lt;language&gt;x21*, and examples/&lt;language&gt;x22*, for all our supported languages.</dd> 
<dt><i>pltr_data</i> (<b>PLPointer</b>(3plplot), input)</dt> 
<dd>Extra parameter to help pass information to <b>pltr0</b>(3plplot), <b>pltr1</b>(3plplot), <b>pltr2</b>(3plplot), or whatever routine that is externally supplied.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
