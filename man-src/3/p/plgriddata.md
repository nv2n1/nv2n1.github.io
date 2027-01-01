---
title: "plgriddata(3)"
name: "plgriddata"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgriddata/"
description: "plgriddata – Grid data from irregularly sampled data"
---

<p><b>plgriddata</b> - Grid data from irregularly sampled data</p> <h2>SYNOPSIS</h2>
<pre><code>plgriddata(x, y, z, npts, xg, nptsx, yg, nptsy, zg, type, data)</code></pre><h2>DESCRIPTION</h2>
<p>Real world data is frequently irregularly sampled, but PLplot 3D plots require data organized as a grid, i.e., with x sample point values independent of y coordinate and vice versa. This function takes irregularly sampled data from the x[npts], y[npts], and z[npts] vectors; reads the desired grid location from the input vectors xg[nptsx] and yg[nptsy]; and returns the interpolated result on that grid using the output matrix zg[nptsx][nptsy]. The algorithm used to interpolate the data to the grid is specified with the argument type which can have one parameter specified in argument data.</p>
<p>Redacted form: General: <b>plgriddata(x, y, z, xg, yg, zg, type, data)</b> Python: <i>zg</i>=<b>plgriddata(x, y, z, xg, yg, type, data)</b></p>

<p>This function is used in example 21.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>The input x vector.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>The input y vector.</dd> 
<dt><i>z</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>The input z vector. Each triple x[i], y[i], z[i] represents one data sample coordinate.</dd> 
<dt><i>npts</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The number of data samples in the x, y and z vectors.</dd> 
<dt><i>xg</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector that specifies the grid spacing in the x direction. Usually xg has nptsx equally spaced values from the minimum to the maximum values of the x input vector.</dd> 
<dt><i>nptsx</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The number of points in the xg vector.</dd> 
<dt><i>yg</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector that specifies the grid spacing in the y direction. Similar to the xg parameter.</dd> 
<dt><i>nptsy</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The number of points in the yg vector.</dd> 
<dt><i>zg</i> (<b>PLFLT_NC_MATRIX</b>(3plplot), output)</dt> 
<dd>The matrix of interpolated results where data lies in the grid specified by xg and yg. Therefore the zg matrix must be dimensioned <i>nptsx</i> by <i>nptsy</i>.</dd> 
<dt><i>type</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The type of grid interpolation algorithm to use, which can be: GRID_CSA: Bivariate Cubic Spline approximation GRID_DTLI: Delaunay Triangulation Linear Interpolation GRID_NNI: Natural Neighbors Interpolation GRID_NNIDW: Nearest Neighbors Inverse Distance Weighted GRID_NNLI: Nearest Neighbors Linear Interpolation GRID_NNAIDW: Nearest Neighbors Around Inverse Distance Weighted For details of the algorithms read the source file plgridd.c.</dd> 
<dt><i>data</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Some gridding algorithms require extra data, which can be specified through this argument. Currently, for algorithm: GRID_NNIDW, data specifies the number of neighbors to use, the lower the value, the noisier (more local) the approximation is. GRID_NNLI, data specifies what a thin triangle is, in the range [1. .. 2.]. High values enable the usage of very thin triangles for interpolation, possibly resulting in error in the approximation. GRID_NNI, only weights greater than data will be accepted. If 0, all weights will be accepted.   </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
