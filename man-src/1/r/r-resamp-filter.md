---
title: "r.resamp.filter(1)"
name: "r-resamp-filter"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-resamp-filter/"
description: "r.resamp.filter – Resamples raster map layers using an analytic kernel."
---

<p><i></i><b>r.resamp.filter</b> - Resamples raster map layers using an analytic kernel.</p> <h2>KEYWORDS</h2>
<p>raster, resample, kernel filter, filter, convolution, FIR, bartlett, blackman, box, gauss, hamming, hann, hermite, lanczos, sinc, parallel</p> <h2>SYNOPSIS</h2>
<p>r.resamp.filter r.resamp.filter --help r.resamp.filter [-n] input=name output=name filter=string[,string,...] [radius=float[,float,...]] [x_radius=float[,float,...]] [y_radius=float[,float,...]] [memory=memory in MB] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Propagate NULLs</dd> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>filter</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Filter kernel(s) <br/> Options: <i>box, bartlett, gauss, normal, hermite, sinc, lanczos1, lanczos2, lanczos3, hann, hamming, blackman</i></dd> 
<dt><b>radius</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Filter radius</dd> 
<dt><b>x_radius</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Filter radius (horizontal)</dd> 
<dt><b>y_radius</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Filter radius (vertical)</dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.resamp.filter</i> resamples an input raster, filtering the input with an analytic kernel. Each output cell is typically calculated based upon a small subset of the input cells, not the entire input. <i>r.resamp.filter</i> performs convolution (i.e. a weighted sum is calculated for every raster cell).</p>
<p>The radii must be given in map units. In order to consider more than one input cell, at least one finite radius must be larger than half the resolution of the input map, otherwise the selected kernels will have no effect.</p>
<p>The module maps the input range to the width of the window function, so wider windows will be &quot;sharper&quot; (have a higher cut-off frequency), e.g. lanczos3 will be sharper than lanczos2.</p>
<p><i>r.resamp.filter</i> implements FIR (finite impulse response) filtering. All of the functions are low-pass filters, as they are symmetric. See Wikipedia: Window function for examples of common window functions and their frequency responses.</p>
<p>A piecewise-continuous function defined by sampled data can be considered a mixture (sum) of the underlying signal and quantisation noise. The intent of a low pass filter is to discard the quantisation noise while retaining the signal. The cut-off frequency is normally chosen according to the sampling frequency, as the quantisation noise is dominated by the sampling frequency and its harmonics. In general, the cut-off frequency is inversely proportional to the width of the central &quot;lobe&quot; of the window function.</p>
<p>When using <i>r.resamp.filter</i> with a specific radius, a specific cut-off frequency regardless of the method is chosen. So while lanczos3 uses 3 times as large a window as lanczos1, the cut-off frequency remains the same. Effectively, the radius is &quot;normalised&quot;.</p>
<p>All of the kernels specified by the <b>filter</b> parameter are multiplied together. Typical usage will use either a single finitie window or an infinite kernel along with a finite window.</p> <h3>Usage hints</h3>
<p>To smooth a map, keeping its resolution, a good starting point is to use the filters <b>gauss,box</b> with the radii <i>0.5 * input</i> <i>resolution</i>, <i>2 * input resolution</i>. See also r.neighbors</p>
<p>When resampling a map to a higher resolution (alternative to interpolation, e.g. r.resamp.interp), a good starting point is to use the filters <b>gauss,box</b> with the radii <i>1.5 * input</i> <i>resolution</i>, <i>3 * input resolution</i>.</p>
<p>When resampling a map to a lower resolution (alternative to aggregation, e.g. r.resamp.stats), a good starting point is to use the filters <b>gauss,box</b> with the radii <i>0.25 * output resolution</i>, <i>1 * output</i> <i>resolution</i>.</p>
<p>These are recommendations for initial settings. The selection of filters and radii might need adjustment according to the actual purpose.</p> <h2>NOTES</h2>
<p>Resampling modules (<i>r.resample, r.resamp.stats, r.resamp.interp,</i> <i>r.resamp.rst, r.resamp.filter</i>) resample the map to match the current region settings.</p>
<p>When using a kernel which can have negative values (sinc, Lanczos), the <i>-n</i> flag should be used. Otherwise, extreme values can arise due to the total weight being close (or even equal) to zero.</p>
<p>Kernels with infinite extent (Gauss, normal, sinc, Hann, Hamming, Blackman) must be used in conjunction with a finite windowing function (box, Bartlett, Hermite, Lanczos).</p>
<p>The way that Lanczos filters are defined, the number of samples is supposed to be proportional to the order (&quot;a&quot; parameter), so lanczos3 should use 3 times as many samples (at the same sampling frequency, i.e. cover 3 times as large a time interval) as lanczos1 in order to get a similar frequency response (higher-order filters will fall off faster, but the frequency at which the fall-off starts should be the same). See Wikipedia: Lanczos-kernel.svg for an illustration. If both graphs were drawn on the same axes, they would have roughly the same shape, but the a=3 window would have a longer tail. By scaling the axes to the same width, the a=3 window has a narrower central lobe.</p>
<p>For longitude-latitude coordinate reference systems, the interpolation algorithm is based on degree fractions, not on the absolute distances between cell centers. Any attempt to implement the latter would violate the integrity of the interpolation method.</p> <h3>PERFORMANCE</h3>
<p>By specifying the number of parallel processes with <b>nprocs</b> option, <i>r.resamp.filter</i> can run faster, see benchmarks below. <br/> <i>Figure: Benchmark shows execution time for different</i> <i>number of cells. See benchmark script in the source code.</i></p>
<p>To reduce the memory requirements to minimum, set option <b>memory</b> to zero. To take advantage of the parallelization, GRASS needs to compiled with OpenMP enabled.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.mfilter,</i> <i>r.resample,</i> <i>r.resamp.interp,</i> <i>r.resamp.rst,</i> <i>r.resamp.stats</i> <i></i></p>
<p>Overview: Interpolation and Resampling in GRASS</p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.resamp.filter source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
