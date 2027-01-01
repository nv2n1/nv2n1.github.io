---
title: "r3.univar(1)"
name: "r3-univar"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-univar/"
description: "r3.univar – Calculates univariate statistics from the non-null cells of a 3D raster map. Statistics include number of cells counted, minimum and maximum cell values, range, arithmetic mean, population variance..."
---

<p><i></i><b>r3.univar</b> - Calculates univariate statistics from the non-null cells of a 3D raster map. <br/> Statistics include number of cells counted, minimum and maximum cell values, range, arithmetic mean, population variance, standard deviation, coefficient of variation, and sum.</p> <h2>KEYWORDS</h2>
<p>raster3d, statistics, univariate statistics</p> <h2>SYNOPSIS</h2>
<p>r3.univar r3.univar --help r3.univar [-get] map=name [zones=name] [output=name] [percentile=float[,float,...]] [separator=character] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Print the stats in shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
<dt><b>-e</b></dt> 
<dd>Calculate extended statistics</dd> 
<dt><b>-t</b></dt> 
<dd>Table output format instead of standard output format [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=csv instead.</dd> 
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
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of 3D raster map</dd> 
<dt><b>zones</b>=<i>name</i></dt> 
<dd>3D Raster map used for zoning, must be of type CELL</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file (if omitted or &quot;-&quot; output to stdout)</dd> 
<dt><b>percentile</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Percentile to calculate (requires extended statistics flag) <br/> Options: <i>0-100</i> <br/> Default: <i>90</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, shell, csv, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>shell</b>: shell script style text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.univar</i> calculates the univariate statistics for a 3D raster map. This includes the number of cells counted, minimum and maximum cell values, range, arithmetic mean, population variance, standard deviation, coefficient of variation, and sum. Statistics are calculated separately for every category/zone found in the <b>zones</b> input map if given. If the <b>-e</b> extended statistics flag is given the 1st quartile, median, 3rd quartile, and given <b>percentile</b> are calculated. If the <b>-g</b> flag is given the results are presented in a format suitable for use in a shell script. If the <b>-t</b> flag is given the results are presented in tabular format with the given field separator. The table can immediately be converted to a vector attribute table which can then be linked to a vector, e.g. the vector that was rasterized to create the <b>zones</b> input raster.</p> <h2>NOTES</h2>
<p>As with most GRASS raster3d modules, <i>r3.univar</i> operates on the voxel array defined by the current 3d region settings, not the original extent and resolution of the input map. See <i>g.region</i>.</p>
<p>This module can use large amounts of system memory when the <b>-e</b> extended statistics flag is used with a very large region setting. If the region is too large the module should exit gracefully with a memory allocation error. Basic statistics can be calculated using any size input region.</p> <h2>EXAMPLE</h2>
<p>Computing univariate statistics of a 3D raster with randomly generated values: <br/>
</p>
<pre># define volume
g.region n=10 s=0 w=0 e=10 b=0 t=10 res=1 res3=1 -p3
# generate random map
r3.mapcalc &quot;random_0_1 = rand(0., 1)&quot;
# compute univariate statistics, along with extended statistics
r3.univar -e map=random_0_1 percentile=98
 100%
total null and non-null cells: 1000
total null cells: 0
Of the non-null cells:
----------------------
n: 1000
minimum: 0.00053905
maximum: 0.998322
range: 0.997783
mean: 0.513676
mean of absolute values: 0.513676
standard deviation: 0.289969
variance: 0.0840821
variation coefficient: 56.4498 %
sum: 513.676463040334
1st quartile: 0.257654
median (even number of cells): 0.524313
3rd quartile: 0.763637
98th percentile: 0.982924
# script style output, along with extended statistics
r3.univar -ge map=random_0_1 percentile=98
n=1000
null_cells=0
cells=1000
min=0.000539049520323687
max=0.998322037540536
range=0.997782988020212
mean=0.513676463040334
mean_of_abs=0.513676463040334
stddev=0.289969154194666
variance=0.0840821103843701
coeff_var=56.4497646005434
sum=513.676463040334
first_quartile=0.257654
median=0.524313
third_quartile=0.763637
percentile_98=0.982924
</pre> <h2>TODO</h2>
<p>To be implemented <i>mode, skewness, kurtosis</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.univar,</i> <i>r.mode,</i> <i>r.quantile,</i> <i>r.series,</i> <i>r3.stats,</i> <i>r.statistics,</i> <i>v.rast.stats,</i> <i>v.univar</i> <i></i></p> <h2>AUTHORS</h2>
<p>Soeren Gebbert <br/> Code is based on r.univar from <br/> Hamish Bowman, Otago University, New Zealand <br/> and Martin Landa <br/> Zonal loop by Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.univar source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:54:43 2026</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
