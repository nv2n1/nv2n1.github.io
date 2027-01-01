---
title: "r.clump(1)"
name: "r-clump"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-clump/"
description: "r.clump – Recategorizes data in a raster map by grouping cells that form physically discrete areas into unique categories."
---

<p><i></i><b>r.clump</b> - Recategorizes data in a raster map by grouping cells that form physically discrete areas into unique categories.</p> <h2>KEYWORDS</h2>
<p>raster, statistics, reclass, clumps</p> <h2>SYNOPSIS</h2>
<p>r.clump r.clump --help r.clump [-dg] input=name[,name,...] [output=name] [title=string] [threshold=float] [minsize=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-d</b></dt> 
<dd>Clump also diagonal cells <br/> Clumps are also traced along diagonal neighboring cells</dd> 
<dt><b>-g</b></dt> 
<dd>Print only the number of clumps in shell script style</dd> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input raster map(s)</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output raster map</dd> 
<dt><b>title</b>=<i>string</i></dt> 
<dd>Title for output raster map</dd> 
<dt><b>threshold</b>=<i>float</i></dt> 
<dd>Threshold to identify similar cells <br/> Valid range: 0 = identical to &lt; 1 = maximal difference <br/> Default: <i>0</i></dd> 
<dt><b>minsize</b>=<i>integer</i></dt> 
<dd>Minimum clump size in cells <br/> Clumps smaller than minsize will be merged to form larger clumps <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.clump</i> finds all areas of contiguous cell category values (connected components) in the input raster map. NULL values in the input are ignored. It assigns a unique category value to each such area (&quot;clump&quot;) in the resulting output raster map.</p>
<p>Category distinctions in the input raster map are preserved. This means that if distinct category values are adjacent, they will NOT be clumped together. The user can run <i>r.reclass</i> prior to <i>r.clump</i> to recategorize cells and reassign cell category values.</p>
<p><i>r.clump</i> can also perform &quot;fuzzy&quot; clumping where neighboring cells that are not identical but similar to each other are clumped together. Here, the spectral distance between two cells is scaled to the range [0, 1] and compared to the <i>threshold</i> value. Cells are clumped together if their spectral distance is ≤ <i>threshold</i>. The result is very sensitive to this <i>threshold</i> value, a recommended start value is 0.01, then increasing or decreasing this value according to the desired output. Once a suitable threshold has been determined, noise can be reduced by merging small clumps with the <i>minsize</i> option.</p>
<p><i>r.clump</i> can also use multiple raster maps of any kind (CELL, FCELL, DCELL) as input. In this case, the spectral distance between cells is used to determine the similarity of two cells. This means that input maps must be metric: the difference cell 1 - cell 2 must make sense. Categorical maps, e.g. land cover, can not be used in this case. Examples for valid input maps are satellite imagery, vegetation indices, elevation, climatic parameters etc.</p> <h2>NOTES</h2>
<p>By default, the resulting clumps are connected only by their four direct neighbors (left, right, top, bottom). The <i>-d</i> flag activates also diagonal clump tracing.</p>
<p><i>r.clump</i> works properly with raster map that contains only &quot;fat&quot; areas (more than a single cell in width). Linear elements (lines that are a single cell wide) may or may not be clumped together depending on the direction of the line - horizontal and vertical lines of cells are considered to be contiguous, but diagonal lines of cells are not considered to be contiguous and are broken up into separate clumps unless the <i>-d</i> flag is used.</p>
<p>A random color table and other support files are generated for the output raster map.</p> <h2>EXAMPLES</h2> <h3>Clumping of a raster map</h3>
<p>Perform clumping on &quot;lakes&quot; map (North Carolina sample dataset) and report area sizes for each lake individually rather by waterbody type: <br/>
</p>
<pre>g.region raster=lakes -p
# report sizes by waterbody type
r.report lakes units=h
# clump per raster polygon
r.clump lakes out=lakes_individual
# report sizes by individual waterbody
r.report lakes_individual units=h
</pre><p><i>Figure: Clumping of rasterized lakes: original lakes map (left) and clumped lakes map (right)</i></p> <h3>Fuzzy clumping on Landsat bands</h3>
<p>Perform fuzzy clumping on Landsat 7 2002 imagery (North Carolina sample dataset) <br/>
</p>
<pre>g.region raster=lsat7_2002_10 -p
r.clump in=lsat7_2002_10,lsat7_2002_20,lsat7_2002_30,lsat7_2002_40,lsat7_2002_50,lsat7_2002_70 \
        out=lsat7_2002_clump threshold=0.045
# reduce noise
r.clump in=lsat7_2002_10,lsat7_2002_20,lsat7_2002_30,lsat7_2002_40,lsat7_2002_50,lsat7_2002_70 \
        out=lsat7_2002_clump_min10 threshold=0.045 minsize=10
</pre><p><i>Figure: Fuzzy clumping on Landsat bands: original RGB composite (left),</i> <i>fuzzy clumped map (middle), and fuzzy clumped with minsize map (right)</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.buffer,</i> <i>r.distance,</i> <i>r.grow,</i> <i>r.mapcalc,</i> <i>r.mfilter,</i> <i>r.neighbors,</i> <i>r.to.vect,</i> <i>r.reclass,</i> <i>r.statistics,</i> <i>r.support</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> Markus Metz (diagonal clump tracing, fuzzy clumping)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.clump source code (history)</p>
<p>Latest change: Saturday Oct 25 22:50:58 2025 in commit: ee87f21833475fd40805f58d1702f7d64478a27b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
