---
title: "i.zc(1)"
name: "i-zc"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-zc/"
description: "i.zc – Zero-crossing \"edge detection\" raster function for image processing."
---

<p><i></i><b>i.zc</b> - Zero-crossing &quot;edge detection&quot; raster function for image processing.</p> <h2>KEYWORDS</h2>
<p>imagery, edges</p> <h2>SYNOPSIS</h2>
<p>i.zc i.zc --help i.zc input=string output=string [width=integer] [threshold=float] [orientations=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Zero crossing raster map</dd> 
<dt><b>width</b>=<i>integer</i></dt> 
<dd>x-y extent of the Gaussian filter <br/> Default: <i>9</i></dd> 
<dt><b>threshold</b>=<i>float</i></dt> 
<dd>Sensitivity of Gaussian filter <br/> Default: <i>1.0</i></dd> 
<dt><b>orientations</b>=<i>integer</i></dt> 
<dd>Number of azimuth directions categorized <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.zc</i> is an image processing module used for edge detection. The raster map produced shows the location of &quot;boundaries&quot; on the input map. Boundaries tend to be found in regions of changing cell values and tend to run perpendicular to the direction of the slope. The algorithm used for edge detection is one of the &quot;zero-crossing&quot; algorithms and is discussed briefly below.</p> <h2>NOTES</h2>
<p>The procedure to find the &quot;edges&quot; in the image is as follows:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>The Fourier transform of the image is taken,</dd> 
<dt><b>2</b></dt> 
<dd>The Fourier transform of the Laplacian of a two-dimensional Gaussian function is used to filter the transformed image,</dd> 
<dt><b>3</b></dt> 
<dd>The result is run through an inverse Fourier transform,</dd> 
<dt><b>4</b></dt> 
<dd>The resulting image is traversed in search of places where the image changes from positive to negative or from negative to positive,</dd> 
<dt><b>5</b></dt> 
<dd>Each cell in the map where the value crosses zero (with a change in value greater than the threshold value) is marked as an edge and an orientation is assigned to it. The resulting raster map layer is output.</dd>
</dl>
<p>The <b>width=</b> parameter determines the x-y extent of the Gaussian filter. The default value is <b>9</b>; higher and lower values can be tested by the user. Increasing the width will result in finding &quot;edges&quot; representing more gradual changes in cell values.</p>
<p>The <b>threshold=</b> parameter determines the &quot;sensitivity&quot; of the Gaussian filter. The default value is <b>1</b>; higher and lower values can be tested by the user. Increasing the threshold value will result in fewer edges being found.</p>
<p>The <b>orientations=</b> value is the number of azimuth directions the cells on the output raster map layer are categorized into (similar to the aspect raster map layer produced by <i>r.slope.aspect</i>. For example, a value of <b>16</b> would result in detected edges being categorized into one of 16 bins depending on the direction of the edge at that point.</p>
<p>The current region definition and mask settings are respected when reading the input map.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.fft,</i> <i>i.ifft,</i> <i>r.mapcalc,</i> <i>r.mfilter,</i> <i>r.slope.aspect</i> <i></i></p> <h2>AUTHOR</h2>
<p>David Satnik, GIS Laboratory, Central Washington University</p> <h2>SOURCE CODE</h2>
<p>Available at: i.zc source code (history)</p>
<p>Latest change: Friday Jan 02 21:25:59 2026 in commit: 83362df5af36c1e7d95fad93dff0a57b4dfde476</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
