---
title: "r.describe(1)"
name: "r-describe"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-describe/"
description: "r.describe – Prints terse list of category values found in a raster map layer."
---

<p><i></i><b>r.describe</b> - Prints terse list of category values found in a raster map layer.</p> <h2>KEYWORDS</h2>
<p>raster, metadata</p> <h2>SYNOPSIS</h2>
<p>r.describe r.describe --help r.describe [-1rndi] map=name [null_value=string] [nsteps=integer] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-1</b></dt> 
<dd>Print the output one value per line</dd> 
<dt><b>-r</b></dt> 
<dd>Only print the range of the data</dd> 
<dt><b>-n</b></dt> 
<dd>Suppress reporting of any NULLs</dd> 
<dt><b>-d</b></dt> 
<dd>Use the current region</dd> 
<dt><b>-i</b></dt> 
<dd>Read floating-point map as integer</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value <br/> Default: <i>*</i></dd> 
<dt><b>nsteps</b>=<i>integer</i></dt> 
<dd>Number of quantization steps <br/> Default: <i>255</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i></i><b>r.describe</b> prints a terse listing of category values found in a user-specified raster map layer.</p>
<p><i></i><b>r.describe</b> ignores the current geographic region and mask, and reads the full extent of the input raster map. This functionality is useful if the user intends to <i>reclassify</i> or <i>rescale</i> the data, since these functions (<i>r.reclass</i> and <i>r.rescale</i>) also ignore the current <i>geographic region</i> and <i>mask</i>.</p>
<p>The <i></i><b>nv</b> parameter sets the string to be used to represent NULL values in the module output; the default is ’*’.</p>
<p>The <i></i><b>nsteps</b> parameter sets the number of quantisation steps to divide into the input raster map.</p> <h2>NOTES</h2> <h3>FLAGS</h3>
<p>If the user selects the <b>-r</b> flag, a range of category values found in the raster map layer will be printed. The range is divided into three groups: negative, positive, and zero. If negative values occur, the minimum and maximum negative values will be printed. If positive values occur, the minimum and maximum positive values will be printed. If zero occurs, this will be indicated. The range report will generally run faster than the full list (the default output).</p>
<p>The <b>-d</b> flag can be used to force <i>r.describe</i> to respect the current region extents when reporting raster map categories. The default behavior is to read the full extent of the input raster map.</p>
<p>If the <b>-1</b> flag is specified, the output appears with one category value/range per line.</p>
<p>The <b>-n</b> flag suppresses the reporting of NULL values.</p> <h2>EXAMPLES</h2>
<p>The following examples are from the Spearfish60 sample dataset:</p> <h3>Print the full list of raster map categories</h3>
<pre>r.describe landcover.30m
* 11 21-23 31 32 41-43 51 71 81-83 85 91 92
</pre> <h3>Print the raster range only</h3>
<pre>r.describe -r landcover.30m
11 thru 92
*
</pre> <h3>Print raster map category range, suppressing nulls</h3>
<pre>r.describe -n landcover.30m
11 21-23 31 32 41-43 51 71 81-83 85 91 92
</pre> <h3>Print raster map categories, one category per line</h3>
<pre>r.describe -1 geology
*
1
2
3
4
5
6
7
8
9
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.mask,</i> <i>r.reclass,</i> <i>r.report,</i> <i>r.rescale,</i> <i>r.stats,</i> <i>r.univar</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.describe source code (history)</p>
<p>Latest change: Thursday Oct 02 14:39:13 2025 in commit: 1850489bf42c72d8dcfe2e4db1738441b4a7dc43</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
