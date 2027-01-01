---
title: "plvect(3)"
name: "plvect"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plvect/"
description: "plvect – Vector plot"
---

<p><b>plvect</b> - Vector plot</p> <h2>SYNOPSIS</h2>
<pre><code>plvect(u, v, nx, ny, scale, pltr, pltr_data)</code></pre><h2>DESCRIPTION</h2>
<p>Draws a plot of vector data contained in the matrices (<i>u</i>[<i>nx</i>][<i>ny</i>],<i>v</i>[<i>nx</i>][<i>ny</i>]) . The scaling factor for the vectors is given by <i>scale</i>. A transformation routine pointed to by <i>pltr</i> with a pointer <i>pltr_data</i> for additional data required by the transformation routine to map indices within the matrices to the world coordinates. The style of the vector arrow may be set using <b>plsvect</b>(3plplot).</p>
<p>Redacted form: <b>plvect(u, v, scale, pltr, pltr_data)</b> where (see above discussion) the pltr, pltr_data callback arguments are sometimes replaced by a tr vector with 6 elements, or xg and yg array arguments with either one or two dimensions.</p>
<p>This function is used in example 22.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>u, v</i> (<b>PLFLT_MATRIX</b>(3plplot), input)</dt> 
<dd>A pair of matrices containing the x and y components of the vector data to be plotted.</dd> 
<dt><i>nx, ny</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Dimensions of the matrices <i>u</i> and <i>v</i>.</dd> 
<dt><i>scale</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Parameter to control the scaling factor of the vectors for plotting. If <i>scale</i> = 0 then the scaling factor is automatically calculated for the data. If <i>scale</i> &lt; 0 then the scaling factor is automatically calculated for the data and then multiplied by -<i>scale</i>. If <i>scale</i> &gt; 0 then the scaling factor is set to <i>scale</i>.</dd> 
<dt><i>pltr</i> (<b>PLTRANSFORM_callback</b>(3plplot), input)</dt> 
<dd>A callback function that defines the transformation between the zero-based indices of the matrices <i>u</i> and <i>v</i> and world coordinates.For the C case, transformation functions are provided in the PLplot library: <b>pltr0</b>(3plplot) for the identity mapping, and <b>pltr1</b>(3plplot) and <b>pltr2</b>(3plplot) for arbitrary mappings respectively defined by vectors and matrices. In addition, C callback routines for the transformation can be supplied by the user such as the mypltr function in examples/c/x09c.c which provides a general linear transformation between index coordinates and world coordinates.For languages other than C you should consult the PLplot documentation for the details concerning how <b>PLTRANSFORM_callback</b>(3plplot) arguments are interfaced. However, in general, a particular pattern of callback-associated arguments such as a tr vector with 6 elements; xg and yg vectors; or xg and yg matrices are respectively interfaced to a linear-transformation routine similar to the above mypltr function; <b>pltr1</b>(3plplot); and <b>pltr2</b>(3plplot). Furthermore, some of our more sophisticated bindings (see, e.g., the PLplot documentation) support native language callbacks for handling index to world-coordinate transformations. Examples of these various approaches are given in examples/&lt;language&gt;x09*, examples/&lt;language&gt;x16*, examples/&lt;language&gt;x20*, examples/&lt;language&gt;x21*, and examples/&lt;language&gt;x22*, for all our supported languages.</dd> 
<dt><i>pltr_data</i> (<b>PLPointer</b>(3plplot), input)</dt> 
<dd>Extra parameter to help pass information to <b>pltr0</b>(3plplot), <b>pltr1</b>(3plplot), <b>pltr2</b>(3plplot), or whatever callback routine that is externally supplied.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
