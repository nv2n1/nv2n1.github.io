---
title: "plimage(3)"
name: "plimage"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plimage/"
description: "plimage – Plot a 2D matrix using cmap1 with automatic color adjustment"
---

<p><b>plimage</b> - Plot a 2D matrix using cmap1 with automatic color adjustment</p> <h2>SYNOPSIS</h2>
<pre><code>plimage(idata, nx, ny, xmin, xmax, ymin, ymax, zmin, zmax, Dxmin, Dxmax, Dymin, Dymax)</code></pre><h2>DESCRIPTION</h2>
<p>Plot a 2D matrix using the cmap1 palette. The color scale is automatically adjusted to use the maximum and minimum values in idata as valuemin and valuemax in a call to <b>plimagefr</b>(3plplot).</p>
<p>Redacted form: General: <b>plimage(idata, xmin, xmax, ymin, ymax, zmin, zmax, Dxmin, Dxmax, Dymin, Dymax) </b></p>

<p>This function is used in example 20.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>idata</i> (<b>PLFLT_MATRIX</b>(3plplot), input)</dt> 
<dd>A matrix containing function values to plot. Should have dimensions of <i>nx</i> by <i>ny</i>.</dd> 
<dt><i>nx, ny</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Dimensions of idata</dd> 
<dt><i>xmin, xmax, ymin, ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The x and y index ranges are linearly transformed to these world coordinate ranges such that idata[0][0] corresponds to (xmin, ymin) and idata[nx - 1][ny - 1] corresponds to (xmax, ymax).</dd> 
<dt><i>zmin, zmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Only data between zmin and zmax (inclusive) will be plotted.</dd> 
<dt><i>Dxmin, Dxmax, Dymin, Dymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Plot only the window of points whose plot coordinates fall inside the window of (Dxmin, Dymin) to (Dxmax, Dymax).  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
