---
title: "r.object.geometry(1)"
name: "r-object-geometry"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-object-geometry/"
description: "r.object.geometry – Calculates geometry parameters for raster objects."
---

<p><i></i><b>r.object.geometry</b> - Calculates geometry parameters for raster objects.</p> <h2>KEYWORDS</h2>
<p>raster, statistics, reclass, clumps</p> <h2>SYNOPSIS</h2>
<p>r.object.geometry r.object.geometry --help r.object.geometry [-m] input=name [output=name] [separator=character] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>Use meters as units instead of cells</dd> 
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
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.object.geometry</i> calculates form statistics of raster objects in the <b>input</b> map and writes it to the <b>output</b> text file (or standard output if no output filename or ’-’ is given), with fields separated by the chosen <b>separator</b>. Objects are defined as clumps of adjacent cells with the same category value (e.g. output of <i>r.clump</i> or <i>i.segment</i>).</p>
<p>By default, values are in pixels. If values in meters is desired, the user can set the <b>-m</b> flag. If the current working region is in lat-long or has non-square pixels, using meters is recommended.</p>
<p>Statistics currently calculated are exactly the same as in <i>v.to.db</i> (except for compact_square and mean coordinates):</p> <ul> <li>area</li> <li>perimeter</li> <li>compact_square (compactness compared to a square: compact_square = 4 * sqrt(area) / perimeter)</li> <li>compact_circle (compactness compared to a circle: compact_circle = perimeter / ( 2 * sqrt(PI * area) ))</li> <li>fractal dimension ( fd = 2 * ( log(perimeter) / log(area + 0.001) ) )</li> <li>mean x coordinate of object (in map units)</li> <li>mean y coordinate of object (in map units)</li>
</ul> <h2>EXAMPLE</h2>
<pre>g.region raster=soilsID
r.object.geometry input=soilsID output=soils_geom.txt
</pre>
<p>The <b>format=json</b> option can be used to change the output format to JSON: <br/>
</p>
<pre>r.object.geometry input=zipcodes format=json
</pre><pre>[
    {
        &quot;category&quot;: 1,
        &quot;area&quot;: 106,
        &quot;perimeter&quot;: 62,
        &quot;compact_circle&quot;: 1.6987670351864215,
        &quot;compact_square&quot;: 0.66423420264432265,
        &quot;fd&quot;: 1.7699924681225903,
        &quot;mean_x&quot;: 631382.07547169807,
        &quot;mean_y&quot;: 222764.15094339623
    },
    {
        &quot;category&quot;: 2,
        &quot;area&quot;: 57,
        &quot;perimeter&quot;: 36,
        &quot;compact_circle&quot;: 1.3451172460704992,
        &quot;compact_square&quot;: 0.83887049280786108,
        &quot;fd&quot;: 1.772672742164326,
        &quot;mean_x&quot;: 643460.52631578944,
        &quot;mean_y&quot;: 217232.45614035087
    },
    {
        &quot;category&quot;: 3,
        &quot;area&quot;: 10,
        &quot;perimeter&quot;: 16,
        &quot;compact_circle&quot;: 1.4272992929222168,
        &quot;compact_square&quot;: 0.79056941504209488,
        &quot;fd&quot;: 2.4081353865496951,
        &quot;mean_x&quot;: 631300,
        &quot;mean_y&quot;: 215450
    },
    {
        &quot;category&quot;: 4,
        &quot;area&quot;: 63,
        &quot;perimeter&quot;: 60,
        &quot;compact_circle&quot;: 2.1324361862292305,
        &quot;compact_square&quot;: 0.52915026221291817,
        &quot;fd&quot;: 1.9764401337147652,
        &quot;mean_x&quot;: 642345.23809523811,
        &quot;mean_y&quot;: 226599.20634920636
    },
    {
        &quot;category&quot;: 5,
        &quot;area&quot;: 491,
        &quot;perimeter&quot;: 156,
        &quot;compact_circle&quot;: 1.9859985189304281,
        &quot;compact_square&quot;: 0.56816717451693177,
        &quot;fd&quot;: 1.6299200778082998,
        &quot;mean_x&quot;: 637912.93279022397,
        &quot;mean_y&quot;: 220636.96537678209
    },
    {
        &quot;category&quot;: 6,
        &quot;area&quot;: 83,
        &quot;perimeter&quot;: 60,
        &quot;compact_circle&quot;: 1.8578355639603314,
        &quot;compact_square&quot;: 0.60736223860961991,
        &quot;fd&quot;: 1.8531256328449071,
        &quot;mean_x&quot;: 635846.38554216863,
        &quot;mean_y&quot;: 227219.8795180723
    }
]
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>i.segment,</i> <i>r.clump,</i> <i>v.to.db</i> <i></i></p> <h2>AUTHORS</h2>
<p>Moritz Lennert <br/> Markus Metz (diagonal clump tracing)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.object.geometry source code (history)</p>
<p>Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
