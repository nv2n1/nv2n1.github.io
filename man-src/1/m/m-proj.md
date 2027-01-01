---
title: "m.proj(1)"
name: "m-proj"
section: "1"
letter: "m"
url: "/docs/linux/man/1-m-proj/"
description: "m.proj – Converts coordinates from one projection to another (cs2cs frontend)."
---

<p><i></i><b>m.proj</b> - Converts coordinates from one projection to another (cs2cs frontend).</p> <h2>KEYWORDS</h2>
<p>miscellaneous, projection, transformation</p> <h2>SYNOPSIS</h2>
<p>m.proj m.proj --help m.proj [-iodec] [coordinates=east,north] [input=name] [output=name] [separator=character] [proj_in=string] [proj_out=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Use LL WGS84 as input and current location as output projection</dd> 
<dt><b>-o</b></dt> 
<dd>Use current location as input and LL WGS84 as output projection</dd> 
<dt><b>-d</b></dt> 
<dd>Output long/lat in decimal degrees, or other projections with many decimal places</dd> 
<dt><b>-e</b></dt> 
<dd>Include input coordinates in output file</dd> 
<dt><b>-c</b></dt> 
<dd>Include column names in output file</dd> 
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
<dt><b>coordinates</b>=<i>east,north</i></dt> 
<dd>Input coordinates to reproject</dd> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of input coordinate file <br/> ’-’ for standard input</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output coordinate file (omit to send to stdout)</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator (format: input[,output]) <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>proj_in</b>=<i>string</i></dt> 
<dd>Input projection parameters (PROJ.4 style)</dd> 
<dt><b>proj_out</b>=<i>string</i></dt> 
<dd>Output projection parameters (PROJ.4 style)</dd>
</dl><h2>DESCRIPTION</h2>
<p>This program allows a user to convert coordinates from one projection to another. Coordinates can be read from one file, converted, and results written to another file. Alternatively, if the <b>input=-</b>, eastings and northings may be passed to the program directly from standard input. If the <b>output</b> option is omitted, the results are sent directly to standard output. In this way <i>m.proj</i> can be used as a simple frontend to the PROJ <i>cs2cs</i> utility. The <b>-i</b> or <b>-o</b> flags make the task especially easy for the common problem of converting to or from lat/long WGS84.</p>
<p><i>Note</i>: This program does not transform GRASS maps, it is designed to determine the equivalent coordinate values of an individual position or list of positions. Use <i>v.proj</i> to reproject vector maps or <i>r.proj</i> for raster maps.</p>
<p>For an introduction to map projections (with PROJ),see the manual page of r.proj.</p> <h2>NOTES</h2>
<p><i>cs2cs</i> expects input data to formatted as x y, so if working with latitude-longitude data be sure to send the x value first, i.e., longitude latitude. Output data will be exported using the same convention.</p>
<p><i>cs2cs</i> will treat a third data column as a z value (elevation) and will modify the value accordingly. This usually translates into small but real differences in that data column.</p>
<p><i>cs2cs</i> does not expect the input stream to contain column headings, only numbers. If your data file has lines you wish to have passed through without being processed, they must start with the ’#’ character.</p>
<p>If sending <i>m.proj</i> data from standard input, be aware that the data is first stored to a temporary file before being processed with <i>cs2cs</i>. It is therefore not advisable to send <i>m.proj</i> data from an open data stream. The module will stop listening for incoming data after 2 seconds of inactivity. You may use the projection parameters gleaned from <i>m.proj</i>’s verbose mode (<b>--verbose</b>) with <i>cs2cs</i> directly in this case.</p>
<p>Custom projection parameters can be used via the <b>proj_in</b> and <b>proj_out</b> options. Full documentation of the projection parameter format may be found on the PROJ website. Using these options will fully override the default parameters the module would normally use.</p>
<p>By using the <b>--verbose</b> verbose flag, the user can see exactly what projection parameters will be used in the conversion as well as some other informative messages.</p>
<p>If output is to lat/long, it will be formatted using PROJ’s Degree:Minute:Second (DMS) convention of DDDdMM’SSS.SS&quot;H. This can be handy if you wish to quickly convert lat/long decimal degree data into its DMS equivalent. <br/> Alternatively, to have <i>m.proj</i> output data in decimal degrees, use the <b>-d</b> flag. This flag can also be used with non-lat/long data to force a higher number of decimal places (the <i>cs2cs</i> default is 2).</p>
<p>Note that Lat/long output can be converted to GRASS’s DMS convention (DDD:MM:SSS.SSSH) by piping the results of <i>m.proj</i> through the <i>sed</i> stream editor as follows. <br/>
</p>
<pre>m.proj -o ... | sed -e ’s/d/:/g’ -e &quot;s/’/:/g&quot;  -e ’s/&quot;//g’
</pre> <h2>EXAMPLES</h2>
<p>The examples are suitable for the North Carolina sample dataset if not stated otherwise:</p> <h3>Reproject vector point coordinate pairs to Long/Lat WGS84</h3>
<p>The <i>m.proj</i> module is designed to work seamlessly with point data exported from the GIS with <i>v.out.ascii</i>, as the following example shows. <br/>
</p>
<pre># Long/Lat WGS84 output in DMS
v.out.ascii bridges | m.proj -o input=-
# Long/Lat WGS84 output in decimal degree
v.out.ascii bridges | m.proj -o -d input=-
</pre> <h3>Reproject Long/Lat WGS84 coordinate pair to current map projection</h3>
<p>To convert a Long/Lat WGS84 coordinate pair to the current map CRS using the <b>-i</b> flag which sets the target projection parameters automatically from the current project definition: <br/>
</p>
<pre>echo &quot;-78.61168178 33.92225767&quot; | m.proj -i input=-
645513.47|19180.31|0.00
</pre>
<p>The same, but load points from a file named waypoints.txt and continue on to import the results into a GRASS vector points map in the current map projection: <br/>
</p>
<pre># check file content
cat waypoints.txt
-78.43977824 33.89587173
-78.54944691 33.88964566
-78.51078074 33.88141495
-77.14037951 35.60543020
# reproject points and generate vector map on the fly
m.proj -i input=waypoints.txt | v.in.ascii input=- output=test_pnts
# verify result
v.db.select test_pnts cat|dbl_1|dbl_2|dbl_3
1|661427.74|16329.14|0
2|651285.43|15586.79|0
3|654867.21|14690.64|0
4|778074.58|207402.6|0
</pre> <h3>Custom projection parameter usage</h3>
<p>To transform points from a UTM projection (here specified with detailed projection definition rather than using an EPSG code) into the Gauss-Krüger Grid System, importing from and exporting to files: <br/>
</p>
<pre>m.proj proj_in=&quot;+proj=utm +name=utm +a=6378137.0 +es=0.006694380 \
    +zone=32 +unfact=1.0&quot; proj_out=&quot;+proj=tmerc +name=tmerc \
    +a=6377397.155 +es=0.0066743720 +lat_0=0.0 +lon_0=9.0 +k=1.0 \
    +x_0=3500000.0&quot; input=utm.coord.txt output=new.gk.coord.txt
</pre>
<p>Projection parameters provided in the above case: +proj (projection type), +name (projection name), +a (ellipsoid: equatorial radius), +es (ellipsoid: eccentricity squared), +zone (zone for the area), +unfact (conversion factor from meters to other units, e.g. feet), +lat_0 (standard parallel), +lon_0 (central meridian), +k (scale factor) and +x_0 (false easting). Sometimes false northing is needed which is coded as +y_0. Internally, the underlying PROJ projection library performs an inverse projection to latitude-longitude and then projects the coordinate list to the target projection.</p>
<p>Datum conversions are automatically handled by the PROJ library if +datum settings are specified on <b>both</b> the input <b>and</b> output projections on the command line. The +towgs84 parameter can be used to define either 3 or 7 term datum transform coefficients, satisfying this requirement.</p>
<p>If a datum is specified there is no need for the +ellps= or underlying parameters, +a=, +es=, etc.</p>
<p>Another custom parameter usage example: <br/>
</p>
<pre>m.proj proj_in=&quot;+proj=tmerc +datum=ire65 +lat_0=53.5 +lon_0=-8 +x_0=200000 \
    +y_0=250000 +k=1.000035&quot; proj_out=&quot;+proj=ll +datum=wgs84&quot; input=wpt.txt
</pre><p>or without datum transformation:
</p><pre>m.proj proj_in=&quot;+proj=tmerc +ellps=modif_airy +lat_0=53.5 +lon_0=-8 +x_0=200000 \
    +y_0=250000 +k=1.000035&quot; proj_out=&quot;+proj=ll +datum=wgs84&quot; input=wpt.txt
</pre>
<p>In this example no datum transformation will take place as a datum was not specified for the input projection. The datum specified for the output projection will thus be silently ignored and may be left out; all that is achieved a simple conversion from projected to geodetic co-ordinates, keeping the same datum (and thus also the same ellipsoid).</p>
<p>For more usage examples, see the documentation for the PROJ <i>cs2cs</i> program.</p> <h2>REFERENCES</h2> <ul> <li>Evenden, G.I. (1990) Cartographic projection procedures for the UNIX environment - a user’s manual. USGS Open-File Report 90-284 (OF90-284.pdf) See also there: Interim Report and 2nd Interim Report on Release 4, Evenden 1994).</li> <li>PROJ Cartographic Projection Library</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>g.proj,</i> <i>r.proj,</i> <i>v.proj,</i> <i>i.rectify,</i> <i>v.in.ascii,</i> <i>v.out.ascii</i> <i></i></p> <h2>AUTHOR</h2>
<p>M. Hamish Bowman, Dept. Marine Science, Otago University, New Zealand <br/> Functionality inspired by the <i>m.proj</i> and <i>m.proj2</i> modules for GRASS GIS 5.</p> <h2>SOURCE CODE</h2>
<p>Available at: m.proj source code (history)</p>
<p>Latest change: Tuesday Oct 21 09:57:14 2025 in commit: fb0165c2d021b7700528aca09c224847be871729</p>
<p>Main index | Miscellaneous index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
