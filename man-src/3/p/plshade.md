---
title: "plshade(3)"
name: "plshade"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plshade/"
description: "plshade – Shade individual region on the basis of value"
---

<p><b>plshade</b> - Shade individual region on the basis of value</p> <h2>SYNOPSIS</h2>
<pre><code>plshade(a, nx, ny, defined, xmin, xmax, ymin, ymax, shade_min, shade_max, sh_cmap, sh_color, sh_width, min_color, min_width, max_color, max_width, fill, rectangular, pltr, pltr_data)</code></pre><h2>DESCRIPTION</h2>
<p>Shade individual region on the basis of value. Use <b>plshades</b>(3plplot) if you want to shade a number of contiguous regions using continuous colors. In particular the edge contours are treated properly in <b>plshades</b>(3plplot). If you attempt to do contiguous regions with <b>plshade</b>(3plplot) the contours at the edge of the shade are partially obliterated by subsequent plots of contiguous shaded regions.</p>
<p>Redacted form: General: <b>plshade(a, defined, xmin, xmax, ymin, ymax, shade_min, shade_max, sh_cmap, sh_color, sh_width, min_color, min_width, max_color, max_width, fill, rectangular, pltr, pltr_data)</b></p>

<p>This function is used in example 15.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>a</i> (<b>PLFLT_MATRIX</b>(3plplot), input)</dt> 
<dd>A matrix containing function values to plot. Should have dimensions of <i>nx</i> by <i>ny</i>.</dd> 
<dt><i>nx</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>First dimension of the matrix &quot;a&quot;.</dd> 
<dt><i>ny</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Second dimension of the matrix &quot;a&quot;.</dd> 
<dt><i>defined</i> (<b>PLDEFINED_callback</b>(3plplot), input)</dt> 
<dd>Callback function specifying the region that should be plotted in the shade plot. This function accepts x and y coordinates as input arguments and must return 1 if the point is to be included in the shade plot and 0 otherwise. If you want to plot the entire shade plot (the usual case), this argument should be set to NULL.</dd> 
<dt><i>xmin, xmax, ymin, ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>See the discussion of <i>pltr</i> below for how these arguments are used (only for the special case when the callback function <i>pltr</i> is not supplied).</dd> 
<dt><i>shade_min</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Defines the lower end of the interval to be shaded. If shade_max &lt;= shade_min, <b>plshade</b>(3plplot) does nothing.</dd> 
<dt><i>shade_max</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Defines the upper end of the interval to be shaded. If shade_max &lt;= shade_min, <b>plshade</b>(3plplot) does nothing.</dd> 
<dt><i>sh_cmap</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Defines color map. If <i>sh_cmap</i>=0, then <i>sh_color</i> is interpreted as a cmap0 (integer) index. If <i>sh_cmap</i>=1, then <i>sh_color</i> is interpreted as a cmap1 argument in the range (0.0-1.0).</dd> 
<dt><i>sh_color</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Defines color map index with integer value if cmap0 or value in range (0.0-1.0) if cmap1.</dd> 
<dt><i>sh_width</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Defines width used by the fill pattern.</dd> 
<dt><i>min_color</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Defines pen color, width used by the boundary of shaded region. The min values are used for the shade_min boundary, and the max values are used on the shade_max boundary. Set color and width to zero for no plotted boundaries.</dd> 
<dt><i>min_width</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Defines pen color, width used by the boundary of shaded region. The min values are used for the shade_min boundary, and the max values are used on the shade_max boundary. Set color and width to zero for no plotted boundaries.</dd> 
<dt><i>max_color</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Defines pen color, width used by the boundary of shaded region. The min values are used for the shade_min boundary, and the max values are used on the shade_max boundary. Set color and width to zero for no plotted boundaries.</dd> 
<dt><i>max_width</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Defines pen color, width used by the boundary of shaded region. The min values are used for the shade_min boundary, and the max values are used on the shade_max boundary. Set color and width to zero for no plotted boundaries.</dd> 
<dt><i>fill</i> (<b>PLFILL_callback</b>(3plplot), input)</dt> 
<dd>Routine used to fill the region. Use <b>plfill</b>(3plplot). Future version of PLplot may have other fill routines.</dd> 
<dt><i>rectangular</i> (<b>PLBOOL</b>(3plplot), input)</dt> 
<dd>Set <i>rectangular</i> to true if rectangles map to rectangles after coordinate transformation with <i>pltrl</i>. Otherwise, set <i>rectangular</i> to false. If <i>rectangular</i> is set to true, plshade tries to save time by filling large rectangles. This optimization fails if the coordinate transformation distorts the shape of rectangles. For example a plot in polar coordinates has to have <i>rectangular</i> set to false.</dd> 
<dt><i>pltr</i> (<b>PLTRANSFORM_callback</b>(3plplot), input)</dt> 
<dd>A callback function that defines the transformation between the zero-based indices of the matrix <i>a</i> and world coordinates. If <i>pltr</i> is not supplied (e.g., is set to NULL in the C case), then the x indices of <i>a</i> are mapped to the range <i>xmin</i> through <i>xmax</i> and the y indices of <i>a</i> are mapped to the range <i>ymin</i> through <i>ymax</i>.For the C case, transformation functions are provided in the PLplot library: <b>pltr0</b>(3plplot) for the identity mapping, and <b>pltr1</b>(3plplot) and <b>pltr2</b>(3plplot) for arbitrary mappings respectively defined by vectors and matrices. In addition, C callback routines for the transformation can be supplied by the user such as the mypltr function in examples/c/x09c.c which provides a general linear transformation between index coordinates and world coordinates.For languages other than C you should consult the PLplot documentation for the details concerning how <b>PLTRANSFORM_callback</b>(3plplot) arguments are interfaced. However, in general, a particular pattern of callback-associated arguments such as a tr vector with 6 elements; xg and yg vectors; or xg and yg matrices are respectively interfaced to a linear-transformation routine similar to the above mypltr function; <b>pltr1</b>(3plplot); and <b>pltr2</b>(3plplot). Furthermore, some of our more sophisticated bindings (see, e.g., the PLplot documentation) support native language callbacks for handling index to world-coordinate transformations. Examples of these various approaches are given in examples/&lt;language&gt;x09*, examples/&lt;language&gt;x16*, examples/&lt;language&gt;x20*, examples/&lt;language&gt;x21*, and examples/&lt;language&gt;x22*, for all our supported languages.</dd> 
<dt><i>pltr_data</i> (<b>PLPointer</b>(3plplot), input)</dt> 
<dd>Extra parameter to help pass information to <b>pltr0</b>(3plplot), <b>pltr1</b>(3plplot), <b>pltr2</b>(3plplot), or whatever routine that is externally supplied.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
