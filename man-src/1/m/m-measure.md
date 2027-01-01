---
title: "m.measure(1)"
name: "m-measure"
section: "1"
letter: "m"
url: "/docs/linux/man/1-m-measure/"
description: "m.measure – Measures the lengths and areas of features."
---

<p><i></i><b>m.measure</b> - Measures the lengths and areas of features.</p> <h2>KEYWORDS</h2>
<p>miscellaneous, measurement, distance, area</p> <h2>SYNOPSIS</h2>
<p>m.measure m.measure --help m.measure [-g] coordinates=east,north[,east,north,...] [units=string] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>coordinates</b>=<i>east,north[,</i><i>east,north</i>,...] <b>[required]</b></dt> 
<dd>Coordinates</dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Units <br/> Default: project map units <br/> Options: <i>miles, feet, meters, kilometers, acres, hectares</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, shell, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>shell</b>: shell script style output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>m.measure</i> provides the user with a way to measure the lengths and areas of lines and polygons. Areas can be stated in acres, hectares, square miles, square feet, square meters and square kilometers.</p> <h2>EXAMPLES</h2>
<p>Distance example in a latitude-longitude coordinate reference system (on great circle, i.e. an orthodrome): <br/>
</p>
<pre>Bonn_DE=&quot;7.09549,50.73438&quot;
Philadelphia_US=&quot;-75.16379,39.95233&quot;
m.measure coordinates=&quot;$Bonn_DE,$Philadelphia_US&quot; units=kilometers
Length:  6217.916452 kilometers
</pre><p><i>Visualization (with d.geodesic) of m.measure distance example</i></p>
<p>As an example for the North Carolina sample dataset, here four points describing a square of 1000m side length: <br/>
</p>
<pre>m.measure units=meters \
  coordinates=922000,2106000,923000,2106000,923000,2107000,922000,2107000
Length:  3000.000000 meters
Area:    1000000.000000 square meters
# script style output:
m.measure -g units=hectares \
  coordinates=922000,2106000,923000,2106000,923000,2107000,922000,2107000
units=meters,square meters
length=3000.000000
area=1000000.000000
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.geodesic</i> <i></i></p> <h2>AUTHORS</h2>
<p>Glynn Clements <br/> Some updates by Martin Landa, CTU in Prague, Czech Republic <br/> Derived from d.measure by James Westervelt, Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: m.measure source code (history)</p>
<p>Latest change: Monday Nov 03 07:16:48 2025 in commit: c96796774942e46bbababcd652d3986d4e295665</p>
<p>Main index | Miscellaneous index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
