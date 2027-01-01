---
title: "plimagefr(3)"
name: "plimagefr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plimagefr/"
description: "plimagefr – Plot a 2D matrix using cmap1"
---

<p><b>plimagefr</b> - Plot a 2D matrix using cmap1</p> <h2>SYNOPSIS</h2>
<pre><code>plimagefr(idata, nx, ny, xmin, xmax, ymin, ymax, zmin, zmax, valuemin, valuemax, pltr, pltr_data)</code></pre><h2>DESCRIPTION</h2>
<p>Plot a 2D matrix using cmap1.</p>
<p>Redacted form: General: <b>plimagefr(idata, xmin, xmax, ymin, ymax, zmin, zmax, valuemin, valuemax, pltr, pltr_data) </b></p>

<p>This function is used in example 20.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>idata</i> (<b>PLFLT_MATRIX</b>(3plplot), input)</dt> 
<dd>A matrix of values (intensities) to plot. Should have dimensions of <i>nx</i> by <i>ny</i>.</dd> 
<dt><i>nx, ny</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Dimensions of idata</dd> 
<dt><i>xmin, xmax, ymin, ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>See the discussion of <i>pltr</i> below for how these arguments are used (only for the special case when the callback function <i>pltr</i> is not supplied).</dd> 
<dt><i>zmin, zmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Only data between zmin and zmax (inclusive) will be plotted.</dd> 
<dt><i>valuemin, valuemax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The minimum and maximum data values to use for value to color mappings. A datum equal to or less than valuemin will be plotted with color 0.0, while a datum equal to or greater than valuemax will be plotted with color 1.0. Data between valuemin and valuemax map linearly to colors in the range (0.0-1.0).</dd> 
<dt><i>pltr</i> (<b>PLTRANSFORM_callback</b>(3plplot), input)</dt> 
<dd>A callback function that defines the transformation between the zero-based indices of the matrix <i>idata</i> and world coordinates. If <i>pltr</i> is not supplied (e.g., is set to NULL in the C case), then the x indices of <i>idata</i> are mapped to the range <i>xmin</i> through <i>xmax</i> and the y indices of <i>idata</i> are mapped to the range <i>ymin</i> through <i>ymax</i>.For the C case, transformation functions are provided in the PLplot library: <b>pltr0</b>(3plplot) for the identity mapping, and <b>pltr1</b>(3plplot) and <b>pltr2</b>(3plplot) for arbitrary mappings respectively defined by vectors and matrices. In addition, C callback routines for the transformation can be supplied by the user such as the mypltr function in examples/c/x09c.c which provides a general linear transformation between index coordinates and world coordinates.For languages other than C you should consult the PLplot documentation for the details concerning how <b>PLTRANSFORM_callback</b>(3plplot) arguments are interfaced. However, in general, a particular pattern of callback-associated arguments such as a tr vector with 6 elements; xg and yg vectors; or xg and yg matrices are respectively interfaced to a linear-transformation routine similar to the above mypltr function; <b>pltr1</b>(3plplot); and <b>pltr2</b>(3plplot). Furthermore, some of our more sophisticated bindings (see, e.g., the PLplot documentation) support native language callbacks for handling index to world-coordinate transformations. Examples of these various approaches are given in examples/&lt;language&gt;x09*, examples/&lt;language&gt;x16*, examples/&lt;language&gt;x20*, examples/&lt;language&gt;x21*, and examples/&lt;language&gt;x22*, for all our supported languages.</dd> 
<dt><i>pltr_data</i> (<b>PLPointer</b>(3plplot), input)</dt> 
<dd>Extra parameter to help pass information to <b>pltr0</b>(3plplot), <b>pltr1</b>(3plplot), <b>pltr2</b>(3plplot), or whatever routine is externally supplied.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
