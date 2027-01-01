---
title: "r.resamp.interp(1)"
name: "r-resamp-interp"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-resamp-interp/"
description: "r.resamp.interp – Resamples raster map to a finer grid using interpolation."
---

<p><i></i><b>r.resamp.interp</b> - Resamples raster map to a finer grid using interpolation.</p> <h2>KEYWORDS</h2>
<p>raster, resample, interpolation, nearest neighbor, bilinear, bicubic, lanczos, parallel</p> <h2>SYNOPSIS</h2>
<p>r.resamp.interp r.resamp.interp --help r.resamp.interp input=name output=name [method=string] [nprocs=integer] [memory=memory in MB] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>method</b>=<i>string</i></dt> 
<dd>Sampling interpolation method <br/> Options: <i>nearest, bilinear, bicubic, lanczos</i> <br/> Default: <i>bilinear</i> <br/> <b>nearest</b>: Nearest-neighbor interpolation <br/> <b>bilinear</b>: Bilinear interpolation <br/> <b>bicubic</b>: Bicubic interpolation</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.resamp.interp</i> resamples an input raster map by interpolating between the neighboring cells via a selectable resampling algorithm. All cells present in the neighborhood of the input raster cell must be non-null to generate a non-null cell in the output raster map. A choice of four interpolation methods is available; each uses the weighted values of a different number of adjacent cells in the input map to determine the value of each cell in the output map as follows:</p> <ul> <li>nearest neighbour (1 cell)</li> <li>bilinear (4 cells)</li> <li>bicubic (16 cells)</li> <li>lanczos (25 cells)</li>
</ul> <p>This module is intended for reinterpolation of continuous data to a different resolution rather than for interpolation from scattered data (use the <i>v.surf.*</i> modules for that purpose).</p> <h2>NOTES</h2>
<p>Resampling modules (<i>r.resample, r.resamp.stats, r.resamp.interp,</i> <i>r.resamp.rst</i>) resample the map to match the current region settings.</p>
<p>Note that for bilinear, bicubic and lanczos interpolation, cells of the output raster that cannot be bounded by the appropriate number of input cell centers are set to NULL (NULL propagation). This could occur due to the input cells being outside the current region, being NULL or masked.</p>
<p>For longitude-latitude coordinate reference systems, the interpolation algorithm is based on degree fractions, not on the absolute distances between cell centers. Any attempt to implement the latter would violate the integrity of the interpolation method.</p> <h3>PERFORMANCE</h3>
<p>By specifying the number of parallel processes with <b>nprocs</b> option, <i>r.resamp.interp</i> can run significantly faster, see benchmarks below. <br/> <i>Figure: Benchmark shows execution time for different</i> <i>number of cells. See benchmark scripts in source code.</i></p>
<p>To reduce the memory requirements to minimum, set option <b>memory</b> to zero. To take advantage of the parallelization, GRASS needs to compiled with OpenMP enabled.</p> <h2>EXAMPLE</h2>
<p>Resample elevation raster map to a higher resolution (from 500m to 250m; North Carolina sample dataset): <br/>
</p>
<pre>g.region raster=elev_state_500m -p
g.region res=250 -ap
r.resamp.interp input=elev_state_500m output=elev_state_250m \
                method=bilinear
</pre><p>Original 500m resolution elevation map</p>
<p>Resampled (bilinear) 250m resolution elevation map</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.resample,</i> <i>r.resamp.filter,</i> <i>r.resamp.rst,</i> <i>r.resamp.stats</i> <i></i></p>
<p>Overview: Interpolation and Resampling in GRASS</p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.resamp.interp source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
