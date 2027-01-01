---
title: "r.stats(1)"
name: "r-stats"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-stats/"
description: "r.stats – Generates area statistics for raster map."
---

<p><i></i><b>r.stats</b> - Generates area statistics for raster map.</p> <h2>KEYWORDS</h2>
<p>raster, statistics</p> <h2>SYNOPSIS</h2>
<p>r.stats r.stats --help r.stats [-acpl1gxArnNCi] input=name[,name,...] [output=name] [separator=character] [null_value=string] [nsteps=integer] [sort=string] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Print area totals in square meters</dd> 
<dt><b>-c</b></dt> 
<dd>Print cell counts (sortable)</dd> 
<dt><b>-p</b></dt> 
<dd>Print approximate (total percent may not be 100%) percents</dd> 
<dt><b>-l</b></dt> 
<dd>Print category labels</dd> 
<dt><b>-1</b></dt> 
<dd>One cell (range) per line</dd> 
<dt><b>-g</b></dt> 
<dd>Print grid coordinates (east and north)</dd> 
<dt><b>-x</b></dt> 
<dd>Print x and y (column and row) <br/> Indexing starts with 1: first column and row are 1</dd> 
<dt><b>-A</b></dt> 
<dd>Print averaged values instead of intervals (floating-point maps only)</dd> 
<dt><b>-r</b></dt> 
<dd>Print raw indexes of floating-point ranges (floating-point maps only)</dd> 
<dt><b>-n</b></dt> 
<dd>Do not report no data value</dd> 
<dt><b>-N</b></dt> 
<dd>Do not report cells where all maps have no data</dd> 
<dt><b>-C</b></dt> 
<dd>Report for cats floating-point ranges (floating-point maps only)</dd> 
<dt><b>-i</b></dt> 
<dd>Read floating-point map as integer (use map’s quant rules)</dd> 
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
<dd>Name of raster map(s) to report on</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file (if omitted or &quot;-&quot; output to stdout)</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value <br/> Default: <i>*</i></dd> 
<dt><b>nsteps</b>=<i>integer</i></dt> 
<dd>Number of floating-point subranges to collect stats from <br/> Default: <i>255</i></dd> 
<dt><b>sort</b>=<i>string</i></dt> 
<dd>Sort output statistics by cell counts <br/> Default: sorted by categories or intervals <br/> Options: <i>asc, desc</i> <br/> <b>asc</b>: Sort by cell counts in ascending order <br/> <b>desc</b>: Sort by cell counts in descending order</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.stats</i> calculates the area present in each of the categories or floating-point intervals of user-selected <b>input</b> raster map. Area statistics are given in units of square meters and/or cell counts. This analysis uses the current geographic region (<i>g.region</i>) and mask settings (<i>r.mask</i>). The output statistics can be saved to a <b>output</b> file.</p>
<p>Area statistics is printed in square meters for each category when <b>-a</b> is given. Similarly if <b>-c</b> flag is chosen, areas will be stated also in number of cells.</p> <h2>NOTES</h2>
<p>If a single raster map is specified, a list of categories will be printed. The <b>-x</b> flag will print x and y (column and row) starting with 1 (both first row and first column are indexed with 1). If multiple raster maps are specified, a cross-tabulation table for each combination of categories in the raster maps will be printed.</p>
<p>For example, if one raster map was specified, the output would look like: <br/>
</p>
<pre>1 1350000.00
2 4940000.00
3 8870000.00
</pre><p>If three raster maps were specified, the output would look like:
</p><pre>0 0 0 8027500.00
0 1 0 1152500.00
1 0 0 164227500.00
1 0 1 2177500.00
1 1 0 140092500.00
1 1 1 3355000.00
2 0 0 31277500.00
2 0 1 2490000.00
2 1 0 24207500.00
2 1 1 1752500.00
3 0 0 17140000.00
3 1 0 11270000.00
3 1 1 2500.00
</pre><p>Within each grouping, the first field represents the category value of first raster map, the second represents the category values associated with second raster map, the third represents category values for third raster map, and the last field gives the area in square meters for the particular combination of these three raster maps’ categories. For example, above, combination 3,1,1 covered 2500 square meters. Fields are separated by the <b>separator</b> option. The output from <i>r.stats</i> is sorted by category or category intervals (for floating-point raster maps).</p><p>Note that the user has only the option of printing out cell statistics in terms of cell counts and/or area totals. Users wishing to use different units than are available here should use <i>r.report</i>.</p> <h2>EXAMPLES</h2> <h3>Report area for each category</h3>
<p>Report area for each category in the single raster map: <br/>
</p>
<pre>g.region raster=geology_30m
r.stats -a in=geology_30m nv=no-data sep=tab
217     71960000.000000
262     19760000.000000
270     67760000.000000
405     25120000.000000
583     2520000.000000
720     480000.000000
766     840000.000000
862     6560000.000000
910     4360000.000000
921     1200000.000000
946     360000.000000
948     80000.000000
no-data 33375200000.000004
</pre> <h3>Report sorted number of cells for each category</h3>
<p>Report sorted number of cells for each category in the single raster map (suppress NULL data): <br/>
</p>
<pre>g.region raster=geology_30m
r.stats -cn input=geology_30m sort=desc
217 1799
270 1694
405 628
262 494
862 164
910 109
583 63
921 30
766 21
720 12
946 9
948 2
</pre> <h3>Report area, number of cells, and percents in multiple raster maps</h3>
<p>Report area, number of cells, and percents (separated by tabs) for each category in multiple raster maps (suppress NULL data): <br/>
</p>
<pre>g.region raster=towns
r.stats -nacp input=towns,urban separator=tab
1       55      23840000.000000 596     11.89%
2       55      13680000.000000 342     6.82%
3       55      1360000.000000  34      0.68%
4       55      16040000.000000 401     8.00%
5       55      98240000.000000 2456    48.98%
6       55      19760000.000000 494     9.85%
</pre> <h3>Report sorted area intervals of floating-point raster map</h3>
<p>Report sorted area for each interval of floating-point input raster map. Number of intervals are given by <b>nsteps</b> option. <br/>
</p>
<pre>g.region raster=elevation
r.stats -an input=elevation nsteps=10 sort=desc separator=tab
95.879221-105.954329    36440000.000000
85.804114-95.879221     30800000.000000
105.954329-116.029436   30080000.000000
116.029436-126.104543   27960000.000000
126.104543-136.17965    26440000.000000
136.17965-146.254757    20880000.000000
75.729007-85.804114     15880000.000000
65.6539-75.729007       6040000.000000
146.254757-156.329865   5720000.000000
55.578793-65.6539       760000.000000
</pre> <h3>JSON Format</h3>
<pre>g.region raster=elevation
r.stats -an input=elevation nsteps=10 sort=desc format=json
</pre><pre>[
    {
        &quot;categories&quot;: [
            {
                &quot;range&quot;: {
                    &quot;from&quot;: 116.02943572998046,
                    &quot;to&quot;: 126.10454292297364
                }
            }
        ],
        &quot;area&quot;: 1188100
    },
    {
        &quot;categories&quot;: [
            {
                &quot;range&quot;: {
                    &quot;from&quot;: 105.9543285369873,
                    &quot;to&quot;: 116.02943572998046
                }
            }
        ],
        &quot;area&quot;: 857300
    },
    {
        &quot;categories&quot;: [
            {
                &quot;range&quot;: {
                    &quot;from&quot;: 126.10454292297364,
                    &quot;to&quot;: 136.17965011596681
                }
            }
        ],
        &quot;area&quot;: 504700
    },
    {
        &quot;categories&quot;: [
            {
                &quot;range&quot;: {
                    &quot;from&quot;: 95.879221343994146,
                    &quot;to&quot;: 105.9543285369873
                }
            }
        ],
        &quot;area&quot;: 336900
    },
    {
        &quot;categories&quot;: [
            {
                &quot;range&quot;: {
                    &quot;from&quot;: 85.804114151000974,
                    &quot;to&quot;: 95.879221343994146
                }
            }
        ],
        &quot;area&quot;: 66500
    }
]
</pre> <h3>Report raster cell counts in multiple raster maps</h3>
<p>Report raster cell counts of landuse and geological categories within zipcode areas: <br/>
</p>
<pre>g.region raster=zipcodes
# landuse/landcover and zipcodes
r.stats -c input=landclass96,zipcodes separator=comma
# landuse/landcover, geology and zipcodes with category labels
r.stats -c input=landclass96,zipcodes,geology_30m separator=comma -l
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.report,</i> <i>r.coin,</i> <i>r.describe,</i> <i>r.stats.quantile,</i> <i>r.stats.zonal,</i> <i>r.statistics,</i> <i>r.univar</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> Sort option by Martin Landa, Czech Technical University in Prague, 2013</p> <h2>SOURCE CODE</h2>
<p>Available at: r.stats source code (history)</p>
<p>Latest change: Thursday Oct 02 14:39:13 2025 in commit: 1850489bf42c72d8dcfe2e4db1738441b4a7dc43</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
