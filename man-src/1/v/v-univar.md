---
title: "v.univar(1)"
name: "v-univar"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-univar/"
description: "v.univar – Calculates univariate statistics of vector map features. Variance and standard deviation is calculated only for points if specified."
---

<p><i></i><b>v.univar</b> - Calculates univariate statistics of vector map features. <br/> Variance and standard deviation is calculated only for points if specified.</p> <h2>KEYWORDS</h2>
<p>vector, statistics, univariate statistics, attribute table, geometry</p> <h2>SYNOPSIS</h2>
<p>v.univar v.univar --help v.univar [-gewd] map=name [layer=string] [type=string[,string,...]] [column=name] [where=sql_query] [percentile=integer] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Print the stats in shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
<dt><b>-e</b></dt> 
<dd>Calculate extended statistics</dd> 
<dt><b>-w</b></dt> 
<dd>Weigh by line length or area size</dd> 
<dt><b>-d</b></dt> 
<dd>Calculate geometric distances instead of attribute statistics</dd> 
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
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area</i> <br/> Default: <i>point,line,area</i></dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>Name of attribute column</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>percentile</b>=<i>integer</i></dt> 
<dd>Percentile to calculate (requires extended statistics flag) <br/> Options: <i>0-100</i> <br/> Default: <i>90</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, shell, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>shell</b>: shell script style text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.univar</i> calculates univariate statistics on (by default) an attribute of, or, through the <b>-d</b> flag on distance between, vector map features. Attributes are read per feature and per category value. This means that if the map contains several features with the same category value, the attribute is read as many times as there are features. On the other hand, if a feature has more than one category value, each attribute value linked to each of the category values of the feature is read. For statistics on one attribute per category value, instead of one attribute per feature and per category, see v.db.univar.</p>
<p>Extended statistics (<b>-e</b>) adds median, 1st and 3rd quartiles, and 90th percentile to the output.</p> <h2>NOTES</h2>
<p>When using the <b>-d</b> flag, univariate statistics of distances between vector features are calculated. The distances from all features to all other features are used. Since the distance from feature A to feature B is the same like the distance from feature B to feature A, that distance is considered only once, i.e. all pairwise distances between features are used. Depending on the selected vector <b>type</b>, distances are calculated as follows:</p> <ul> <li><b>type=point</b>: point distances are considered;</li> <li><b>type=line</b>: line to line distances are considered;</li> <li><b>type=area</b>: not supported, use <b>type=centroid</b> instead (and see v.distance for calculating distances between areas)</li>
</ul> <h2>EXAMPLES</h2>
<p>The examples are based on the North Carolina sample dataset.</p> <h3>Example dataset preparation</h3>
<pre>g.region raster=elevation -p
v.random output=samples npoints=100
v.db.addtable map=samples columns=&quot;heights double precision&quot;
v.what.rast map=samples rast=elevation column=heights
v.db.select map=samples
</pre> <h3>Calculate height attribute statistics</h3>
<pre>v.univar -e samples column=heights type=point
number of features with non NULL attribute: 100
number of missing attributes: 0
number of NULL attributes: 0
minimum: 57.2799
maximum: 148.903
range: 91.6235
sum: 10825.6
mean: 108.256
mean of absolute values: 108.256
population standard deviation: 20.2572
population variance: 410.356
population coefficient of variation: 0.187123
sample standard deviation: 20.3593
sample variance: 414.501
kurtosis: -0.856767
skewness: 0.162093
1st quartile: 90.531
median (even number of cells): 106.518
3rd quartile: 126.274
90th percentile: 135.023
</pre> <h3>Compare to statistics of original raster map</h3>
<pre>r.univar -e elevation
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
90th percentile: 138.66
</pre> <h3>Calculate statistic of distance between sampling points</h3>
<pre>v.univar -d samples type=point
number of primitives: 100
number of non zero distances: 4851
number of zero distances: 0
minimum: 69.9038
maximum: 18727.7
range: 18657.8
sum: 3.51907e+07
mean: 7254.33
mean of absolute values: 7254.33
population standard deviation: 3468.53
population variance: 1.20307e+07
population coefficient of variation: 0.478132
sample standard deviation: 3468.89
sample variance: 1.20332e+07
kurtosis: -0.605406
skewness: 0.238688
</pre> <h3>Output in JSON format</h3>
<pre>v.univar -e samples column=heights type=point format=json
</pre>
<p>will output the results in JSON format: <br/>
</p>
<pre>{
    &quot;n&quot;: 1832,
    &quot;missing&quot;: 0,
    &quot;nnull&quot;: 0,
    &quot;min&quot;: 166.946991,
    &quot;max&quot;: 2729482.25,
    &quot;range&quot;: 2729315.3030090001,
    &quot;sum&quot;: 78876146.145385057,
    &quot;mean&quot;: 43054.664926520229,
    &quot;mean_abs&quot;: 43054.664926520229,
    &quot;population_stddev&quot;: 132689.08650029532,
    &quot;population_variance&quot;: 17606393676.282852,
    &quot;population_coeff_variation&quot;: 3.0818747916573215,
    &quot;sample_stddev&quot;: 132725.31560308655,
    &quot;sample_variance&quot;: 17616009401.938931,
    &quot;kurtosis&quot;: 139.15698418811229,
    &quot;skewness&quot;: 9.7065048189730767,
    &quot;first_quartile&quot;: 3699.3234859999998,
    &quot;median&quot;: 10308.4453125,
    &quot;third_quartile&quot;: 29259.074218999998,
    &quot;percentiles&quot;: [
        {
            &quot;percentile&quot;: 90,
            &quot;value&quot;: 86449.734375
        }
    ]
}
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.univar,</i> <i>r.univar,</i> <i>v.db.univar,</i> <i>v.distance,</i> <i>v.neighbors,</i> <i>v.qcount</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-irst</p>
<p>extended by: <br/> Hamish Bowman, University of Otago, New Zealand <br/> Martin Landa</p> <h2>SOURCE CODE</h2>
<p>Available at: v.univar source code (history)</p>
<p>Latest change: Thursday Oct 02 14:39:13 2025 in commit: 1850489bf42c72d8dcfe2e4db1738441b4a7dc43</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
