---
title: "r.what(1)"
name: "r-what"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-what/"
description: "r.what – Queries raster maps on their category values and category labels."
---

<p><i></i><b>r.what</b> - Queries raster maps on their category values and category labels.</p> <h2>KEYWORDS</h2>
<p>raster, querying, position</p> <h2>SYNOPSIS</h2>
<p>r.what r.what --help r.what [-nfricv] map=name[,name,...] [coordinates=east,north] [points=name] [null_value=string] [output=name] [separator=character] format=name [cache=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Output header row</dd> 
<dt><b>-f</b></dt> 
<dd>Show the category labels of the grid cell(s)</dd> 
<dt><b>-r</b></dt> 
<dd>Output color values as RRR:GGG:BBB</dd> 
<dt><b>-i</b></dt> 
<dd>Output integer category values, not cell values</dd> 
<dt><b>-c</b></dt> 
<dd>Turn on cache reporting</dd> 
<dt><b>-v</b></dt> 
<dd>Show the category for vector points map</dd> 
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
<dd>Name of existing raster map(s) to query</dd> 
<dt><b>coordinates</b>=<i>east,north</i></dt> 
<dd>Coordinates for query</dd> 
<dt><b>points</b>=<i>name</i></dt> 
<dd>Name of vector points map for query <br/> Or data source for direct OGR access</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value <br/> Default: <i>*</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file (if omitted or &quot;-&quot; output to stdout)</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd> 
<dt><b>cache</b>=<i>integer</i></dt> 
<dd>Size of point cache <br/> Default: <i>500</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.what</i> outputs the category values and (optionally) the category labels associated with user-specified locations on raster input map(s). Locations are specified as geographic x,y coordinate pairs (i.e., pair of eastings and northings); the user can also (optionally) associate a label with each location.</p>
<p>The input coordinates can be entered directly on the command line via <b>coordinates</b> parameter, or redirected via stdin from an input text file, script, or piped from another program (like <i>v.out.ascii</i>). Coordinates can be given also as a vector points map (<b>points</b>).</p>
<p>If none of the above input methods are used and the module is run from the terminal prompt, the program will interactively query the user for point locations and labels.</p>
<p>Each line of the input consists of an easting, a northing, and an optional label, which are separated by spaces. In interactive mode, the word &quot;end&quot; must be typed after the last pair of input coordinates.</p>
<p><i>r.what</i> output consists of the input geographic location and label, and, for each user-named raster map layer, the category value, and (if the <b>-f</b> label flag is specified) the category label associated with the cell(s) at this geographic location.</p> <h2>EXAMPLES</h2> <h3>Input coordinates given as an option</h3>
<p>The module’s <b>coordinates</b> parameter can be used to enter coordinate pairs directly. The maximum number of pairs will be limited by your system’s maximum input line length (e.g. 4096 characters). <br/>
</p>
<pre>g.region raster=landuse96_28m,aspect -p
r.what map=landuse96_28m,aspect coordinates=633614.08,224125.12,632972.36,225382.87 -f
633614.08|224125.12||2|Low Intensity Developed|209.5939|209 degrees ccw from east
632972.36|225382.87||15|Southern Yellow Pine|140.7571|140 degrees ccw from east
</pre> <h3>Input coordinates given as a vector points map</h3>
<p>Coordinates can be read from existing vector points map by specifying <b>points</b> option. Other features than points or centroids are ignored. Example: query North Carolina county number for each community college: <br/>
</p>
<pre>g.region raster=boundary_county_500m -p
r.what map=boundary_county_500m points=comm_colleges
145096.859150|154534.264884||39
616341.437150|146049.750884||51
...
</pre> <h3>Input coordinates given as a vector points map with cats</h3>
<p>Coordinates can be read from existing vector points map by specifying <b>points</b> option. Other features than points or centroids are ignored. Using the <b>v</b> flag you can get also the cat for each feature. Example: query North Carolina county number for each community college: <br/>
</p>
<pre>g.region raster=boundary_county_500m -p
r.what map=boundary_county_500m points=comm_colleges -v
1|145096.859150|154534.264884||39
2|616341.437150|146049.750884||51
...
</pre> <h3>Input coordinates given as a vector points map, output into CSV file</h3>
<p>Coordinates can be read from existing vector points map by specifying <b>points</b> option. Other features than points or centroids are ignored. The output is stored in a CSV file including header row. Example: query North Carolina county number for each community college: <br/>
</p>
<pre>g.region raster=boundary_county_500m -p
r.what map=boundary_county_500m points=comm_colleges \
       separator=comma output=result.csv -n
cat result.csv
easting,northing,site_name,boundary_county_500m
145096.859150,154534.264884,,39
616341.437150,146049.750884,,51
410595.719150,174301.828884,,71
...
</pre> <h3>Input from a text file containing coordinates</h3>
<p>The contents of an ASCII text file can be redirected to <i>r.what</i> as follows. If we have a file called <i>input_coord.txt</i> containing the whitespace separated coordinates and optionally labels, the resulting raster map values are extracted: <br/>
</p>
<pre>cat input_coord.txt
633614.08 224125.12 site 1
632972.36 225382.87 site 2
r.what map=landuse96_28m,aspect &lt; input_coord.txt
633614.08|224125.12|site 1|2|209.5939
632972.36|225382.87|site 2|15|140.7571
</pre> <h3>Input from standard input on the command line</h3>
<p>Input coordinates may be given directly from standard input (stdin), for example (input data appears between the &quot;EOF&quot; markers): <br/>
</p>
<pre>r.what map=landuse96_28m,aspect &lt;&lt; EOF
633614.08 224125.12 site 1
632972.36 225382.87 site 2
EOF
633614.08|224125.12|site 1|2|209.5939
632972.36|225382.87|site 2|15|140.7571
</pre><pre>echo &quot;633614.08 224125.12&quot; | r.what map=landuse96_28m,aspect
633614.08|224125.12||2|209.5939
</pre> <h3>Input coordinates piped from another program</h3>
<p>The input coordinates may be &quot;piped&quot; from the standard output (stdout) of another program. In the next example, vector point coordinates are piped from the <i>v.out.ascii</i> module. <br/>
</p>
<pre>v.out.ascii comm_colleges separator=space | r.what map=boundary_county_500m
145096.8591495|154534.26488388|1|39
616341.4371495|146049.75088388|2|51
410595.7191495|174301.82888388|3|71
...
</pre> <h3>Output containing raster map category labels</h3>
<p>Here we use the <b>-f</b> label flag to enable the output of category labels associated with the raster cell(s), as well as values (categorical maps only). <br/>
</p>
<pre>r.what -f map=landuse96_28m,aspect &lt;&lt; EOF
633614.08 224125.12 site 1
632972.36 225382.87 site 2
EOF
633614.08|224125.12|site 1|2|Low Intensity Developed|209.5939|209 degrees ccw from east
632972.36|225382.87|site 2|15|Southern Yellow Pine|140.7571|140 degrees ccw from east
</pre> <h2>NOTE</h2>
<p>The maximum number of raster map layers that can be queried at one time is 400.</p> <h2>TODO</h2> <dl> 
<dt>•</dt> 
<dd>Fix <b>400 maps</b> limit</dd>
</dl> <h2>SEE ALSO</h2>
<p><i></i> <i>r.category,</i> <i>r.report,</i> <i>r.stats,</i> <i>r.series,</i> <i>r.univar,</i> <i>v.what,</i> <i>v.what.rast,</i> <i>v.what.vect</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> Vector point input added by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: r.what source code (history)</p>
<p>Latest change: Monday Dec 22 18:07:47 2025 in commit: cd86ea812e29ba28776cf5a102bf59288f49ce41</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
