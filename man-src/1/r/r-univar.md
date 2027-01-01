---
title: "r.univar(1)"
name: "r-univar"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-univar/"
description: "r.univar – Calculates univariate statistics from the non-null cells of a raster map. Statistics include number of cells counted, minimum and maximum cell values, range, arithmetic mean, population variance, standard..."
---

<p><i></i><b>r.univar</b> - Calculates univariate statistics from the non-null cells of a raster map. <br/> Statistics include number of cells counted, minimum and maximum cell values, range, arithmetic mean, population variance, standard deviation, coefficient of variation, and sum.</p> <h2>KEYWORDS</h2>
<p>raster, statistics, univariate statistics, zonal statistics, parallel</p> <h2>SYNOPSIS</h2>
<p>r.univar r.univar --help r.univar [-getr] map=name[,name,...] [zones=name] [output=name] [percentile=float[,float,...]] [nprocs=integer] [separator=character] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Print the stats in shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
<dt><b>-e</b></dt> 
<dd>Calculate extended statistics</dd> 
<dt><b>-t</b></dt> 
<dd>Table output format instead of standard output format [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=csv instead.</dd> 
<dt><b>-r</b></dt> 
<dd>Use the native resolution and extent of the raster map, instead of the current region</dd> 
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
<dt><b>map</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of raster map(s)</dd> 
<dt><b>zones</b>=<i>name</i></dt> 
<dd>Raster map used for zoning, must be of type CELL</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file (if omitted or &quot;-&quot; output to stdout)</dd> 
<dt><b>percentile</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Percentile to calculate (requires extended statistics flag) <br/> Options: <i>0-100</i> <br/> Default: <i>90</i></dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, shell, csv, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>shell</b>: shell script style text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.univar</i> calculates the univariate statistics of one or several raster map(s). This includes the number of cells counted, minimum and maximum cell values, range, arithmetic mean, population variance, standard deviation, coefficient of variation, and sum. Statistics are calculated separately for every category/zone found in the <b>zones</b> input map if given. If the <b>-e</b> extended statistics flag is given the 1st quartile, median, 3rd quartile, and given <b>percentile</b> are calculated. If the <b>-g</b> flag is given the results are presented in a format suitable for use in a shell script. If the <b>-t</b> flag is given the results are presented in tabular format with the given field separator. The table can immediately be converted to a vector attribute table which can then be linked to a vector, e.g. the vector that was rasterized to create the <b>zones</b> input raster.</p>
<p>When multiple input maps are given to <i>r.univar</i>, the overall statistics are calculated. This is useful for a time series of the same variable, as well as for the case of a segmented/tiled dataset. Allowing multiple raster maps to be specified saves the user from using a temporary raster map for the result of <i>r.series</i> or <i>r.patch</i>.</p> <h2>NOTES</h2>
<p>As with most GRASS raster modules, <i>r.univar</i> operates on the raster array defined by the current region settings, not the original extent and resolution of the input map. See <i>g.region</i>, but also the wiki page on the computational region to understand the impact of the region settings on the calculations.</p>
<p>This module can use large amounts of system memory when the <b>-e</b> extended statistics flag is used with a very large region setting. If the region is too large the module should exit gracefully with a memory allocation error. Basic statistics can be calculated using any size input region. Extended statistics can be calculated using <i>r.stats.quantile</i>.</p>
<p>Without a <b>zones</b> input raster, the <i>r.quantile</i> module will be significantly more efficient for calculating percentiles with large maps.</p>
<p>For calculating univariate statistics from a raster map based on vector polygon map and uploads statistics to new attribute columns, see <i>v.rast.stats</i>.</p> <h3>PERFORMANCE</h3>
<p><i>r.univar</i> supports parallel processing using OpenMP. The user can specify the number of threads to be used with the <b>nprocs</b> parameter. However, parallelization is disabled when the raster mask is set.</p>
<p>Due to the differences in summation order, users may encounter small floating points discrepancies when <i>r.univar</i> is run on very large raster files when different <b>nprocs</b> parameters are used. However, since the work allocation among threads is static, users should expect to have the same results when run with the same number of threads. <br/> <i>Figure: Benchmark shows execution time for different</i> <i>number of cells and cores. See benchmark scripts in source code. </i></p> <h2>EXAMPLES</h2> <h3>Univariate statistics</h3>
<p>In this example, the raster map elevation in the North Carolina sample dataset is used to calculate univariate statistics: <br/>
</p>
<pre>g.region raster=elevation -p
# standard output, along with extended statistics
r.univar -e elevation percentile=98
total null and non-null cells: 2025000
total null cells: 0
Of the non-null cells:
----------------------
n: 2025000
minimum: 55.5788
maximum: 156.33
range: 100.751
mean: 110.375
mean of absolute values: 110.375
standard deviation: 20.3153
variance: 412.712
variation coefficient: 18.4057 %
sum: 223510266.558102
1st quartile: 94.79
median (even number of cells): 108.88
3rd quartile: 126.792
98th percentile: 147.727
# script style output, along with extended statistics
r.univar -ge elevation percentile=98
n=2025000
null_cells=0
cells=2025000
min=55.5787925720215
max=156.329864501953
range=100.751071929932
mean=110.375440275606
mean_of_abs=110.375440275606
stddev=20.3153233205981
variance=412.712361620436
coeff_var=18.4056555243368
sum=223510266.558102
first_quartile=94.79
median=108.88
third_quartile=126.792
percentile_98=147.727
</pre> <h3>Zonal statistics</h3>
<p>In this example, the raster polygon map basins in the North Carolina sample dataset is used to calculate raster statistics for zones for elevation raster map: <br/>
</p>
<pre>g.region raster=basins -p
</pre>
<p>This will set and print computational region in the format: <br/>
</p>
<pre>projection: 99 (Lambert Conformal Conic)
zone:       0
datum:      nad83
ellipsoid:  a=6378137 es=0.006694380022900787
north:      228500
south:      215000
west:       630000
east:       645000
nsres:      10
ewres:      10
rows:       1350
cols:       1500
cells:      2025000
</pre>
<p>Check basin’s IDs using: <br/>
</p>
<pre>r.category basins
</pre>
<p>This will print them in the format: <br/>
</p>
<pre>2
4
6
8
10
12
14
16
18
20
22
24
26
28
30
</pre>
<p>Visualization of them underlying elevation map can be created as: <br/>
</p>
<pre>d.mon wx0
d.rast map=elevation
r.colors map=elevation color=grey
d.rast map=basins
r.colors map=basins color=bgyr
d.legend raster=basins use=2,4,6,8,10,12,14,16,18,20,22,24,26,28,30
d.barscale
</pre><p><i>Figure: Zones (basins, opacity: 60%) with underlying elevation map</i> <i>for North Carolina sample dataset.</i></p>
<p>Then statistics for elevation can be calculated separately for every zone, i.e. basin found in the <b>zones</b> parameter: <br/>
</p>
<pre>r.univar -t map=elevation zones=basins separator=comma \
         output=basin_elev_zonal.csv
</pre><p>This will print information in the format:
</p><pre>zone,label,non_null_cells,null_cells,min,max,range,mean,mean_of_abs,
stddev,variance,coeff_var,sum,sum_abs2,,116975,0,55.5787925720215,
133.147018432617,77.5682258605957,92.1196971445722,92.1196971445722,
15.1475301152556,229.447668592576,16.4433129773355,10775701.5734863,
10775701.57348634,,75480,0,61.7890930175781,110.348838806152,
48.5597457885742,83.7808205765268,83.7808205765268,11.6451777476995,
135.610164775515,13.8995747088232,6323776.33711624,6323776.33711624
6,,1137,0,66.9641571044922,83.2070922851562,16.2429351806641,
73.1900814395257,73.1900814395257,4.15733292896409,17.2834170822492,
5.68018623179036,83217.1225967407,83217.12259674078,,80506,
0,67.4670791625977,147.161514282227, ...
</pre><p>Comma Separated Values (CSV) file is best viewed through a spreadsheet program such as Microsoft Excel, Libre/Open Office Calc or Google Docs:
<br/>
<i>Figure: Raster statistics for zones (basins, North Carolina sample</i> <i>dataset) viewed through Libre/Open Office Calc.</i></p><h3>JSON Output</h3>
<pre>r.univar -e elevation percentile=98 format=json
</pre>
<p>will output the results in JSON format: <br/>
</p>
<pre>{
    &quot;n&quot;: 2025000,
    &quot;null_cells&quot;: 0,
    &quot;cells&quot;: 2025000,
    &quot;min&quot;: 55.578792572021484,
    &quot;max&quot;: 156.32986450195312,
    &quot;range&quot;: 100.75107192993164,
    &quot;mean&quot;: 110.37544027560575,
    &quot;mean_of_abs&quot;: 110.37544027560575,
    &quot;stddev&quot;: 20.315323320598083,
    &quot;variance&quot;: 412.7123616204363,
    &quot;coeff_var&quot;: 18.40565552433679,
    &quot;sum&quot;: 223510266.55810165,
    &quot;first_quartile&quot;: 94.789985656738281,
    &quot;median&quot;: 108.87990570068359,
    &quot;third_quartile&quot;: 126.79196929931641,
    &quot;percentiles&quot;: [
        {
            &quot;percentile&quot;: 98,
            &quot;value&quot;: 147.7265625
        }
    ]
}
</pre> <h2>TODO</h2>
<p>To be implemented <i>mode, skewness, kurtosis</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r3.univar,</i> <i>r.mode,</i> <i>r.quantile,</i> <i>r.series,</i> <i>r.stats,</i> <i>r.stats.quantile,</i> <i>r.stats.zonal,</i> <i>r.statistics,</i> <i>v.rast.stats,</i> <i>v.univar</i> <i></i></p> <h2>AUTHORS</h2>
<p>Hamish Bowman, Otago University, New Zealand <br/> Extended statistics by Martin Landa <br/> Multiple input map support by Ivan Shmakov <br/> Zonal loop by Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.univar source code (history)</p>
<p>Latest change: Thursday Jan 22 21:46:05 2026 in commit: b166c0257c3668569cdf27cf116707c43c9088a4</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
