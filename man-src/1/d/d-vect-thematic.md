---
title: "d.vect.thematic(1)"
name: "d-vect-thematic"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-vect-thematic/"
description: "d.vect.thematic – Displays a thematic vector map in the active graphics frame."
---

<p><i></i><b>d.vect.thematic</b> - Displays a thematic vector map in the active graphics frame.</p> <h2>KEYWORDS</h2>
<p>display, cartography, choropleth map, legend</p> <h2>SYNOPSIS</h2>
<p>d.vect.thematic d.vect.thematic --help d.vect.thematic [-lnes] map=name [layer=string] column=name [breaks=string[,string,...]] [algorithm=string] [nclasses=integer] colors=string[,string,...] [where=sql_query] [boundary_width=integer] [boundary_color=name] [icon=string] [size=float] [icon_line=string] [icon_area=string] [legend_title=string] [legendfile=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-l</b></dt> 
<dd>Create legend information and send to stdout</dd> 
<dt><b>-n</b></dt> 
<dd>Do not draw map, only output the legend information</dd> 
<dt><b>-e</b></dt> 
<dd>[DEPRECATED] When printing legend info, include extended statistical info from classification algorithm</dd> 
<dt><b>-s</b></dt> 
<dd>Do not show this layer in vector legend</dd> 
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
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Layer number. If -1, all layers are displayed. <br/> Default: <i>1</i></dd> 
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute column to be classified</dd> 
<dt><b>breaks</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Class breaks, without minimum and maximum</dd> 
<dt><b>algorithm</b>=<i>string</i></dt> 
<dd>Algorithm to use for classification <br/> Options: <i>int, std, qua, equ, dis</i> <br/> <b>int</b>: simple intervals <br/> <b>std</b>: standard deviations <br/> <b>qua</b>: quantiles <br/> <b>equ</b>: equiprobable (normal distribution) <br/> <b>dis</b>: discontinuities</dd> 
<dt><b>nclasses</b>=<i>integer</i></dt> 
<dd>Number of classes to define</dd> 
<dt><b>colors</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Colors (one per class)</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>boundary_width</b>=<i>integer</i></dt> 
<dd>Boundary width <br/> Default: <i>1</i></dd> 
<dt><b>boundary_color</b>=<i>name</i></dt> 
<dd>Boundary color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>black</i></dd> 
<dt><b>icon</b>=<i>string</i></dt> 
<dd>Point and centroid symbol <br/> Options: <i>basic/arrow, basic/arrow1, basic/arrow2, basic/arrow3, basic/box, basic/circle, basic/cross1, basic/cross2, basic/cross3, basic/diamond, basic/hexagon, basic/marker, basic/octagon, basic/pin, basic/pin_dot, basic/point, basic/pushpin, basic/star, basic/triangle, basic/x, demo/muchomurka, demo/smrk, extra/4pt_star, extra/adcp, extra/airport, extra/alpha_flag, extra/bridge, extra/dim_arrow, extra/dive_flag, extra/fiducial, extra/fish, extra/half-box, extra/half-circle, extra/offbox_ne, extra/offbox_nw, extra/offbox_se, extra/offbox_sw, extra/pentagon, extra/ping, extra/ring, extra/simple_zia, extra/target, geology/circle_cross, geology/half-arrow_left, geology/half-arrow_right, geology/strike_box, geology/strike_circle, geology/strike_cleavage, geology/strike_half-bowtie, geology/strike_line, geology/strike_parallel, geology/strike_triangle, legend/area, legend/area_curved, legend/line, legend/line_crooked, n_arrows/basic_compass, n_arrows/fancy_compass, n_arrows/n_arrow1a, n_arrows/n_arrow1b, n_arrows/n_arrow2, n_arrows/n_arrow3, n_arrows/n_arrow4, n_arrows/n_arrow5, n_arrows/n_arrow6, n_arrows/n_arrow7a, n_arrows/n_arrow7b, n_arrows/n_arrow8a, n_arrows/n_arrow8b, n_arrows/n_arrow9</i> <br/> Default: <i>basic/x</i></dd> 
<dt><b>size</b>=<i>float</i></dt> 
<dd>Symbol size <br/> Default: <i>5</i></dd> 
<dt><b>icon_line</b>=<i>string</i></dt> 
<dd>Legend symbol for lines <br/> Options: <i>basic/arrow, basic/arrow1, basic/arrow2, basic/arrow3, basic/box, basic/circle, basic/cross1, basic/cross2, basic/cross3, basic/diamond, basic/hexagon, basic/marker, basic/octagon, basic/pin, basic/pin_dot, basic/point, basic/pushpin, basic/star, basic/triangle, basic/x, demo/muchomurka, demo/smrk, extra/4pt_star, extra/adcp, extra/airport, extra/alpha_flag, extra/bridge, extra/dim_arrow, extra/dive_flag, extra/fiducial, extra/fish, extra/half-box, extra/half-circle, extra/offbox_ne, extra/offbox_nw, extra/offbox_se, extra/offbox_sw, extra/pentagon, extra/ping, extra/ring, extra/simple_zia, extra/target, geology/circle_cross, geology/half-arrow_left, geology/half-arrow_right, geology/strike_box, geology/strike_circle, geology/strike_cleavage, geology/strike_half-bowtie, geology/strike_line, geology/strike_parallel, geology/strike_triangle, legend/area, legend/area_curved, legend/line, legend/line_crooked, n_arrows/basic_compass, n_arrows/fancy_compass, n_arrows/n_arrow1a, n_arrows/n_arrow1b, n_arrows/n_arrow2, n_arrows/n_arrow3, n_arrows/n_arrow4, n_arrows/n_arrow5, n_arrows/n_arrow6, n_arrows/n_arrow7a, n_arrows/n_arrow7b, n_arrows/n_arrow8a, n_arrows/n_arrow8b, n_arrows/n_arrow9</i> <br/> Default: <i>legend/line</i></dd> 
<dt><b>icon_area</b>=<i>string</i></dt> 
<dd>Legend symbol for areas <br/> Options: <i>basic/arrow, basic/arrow1, basic/arrow2, basic/arrow3, basic/box, basic/circle, basic/cross1, basic/cross2, basic/cross3, basic/diamond, basic/hexagon, basic/marker, basic/octagon, basic/pin, basic/pin_dot, basic/point, basic/pushpin, basic/star, basic/triangle, basic/x, demo/muchomurka, demo/smrk, extra/4pt_star, extra/adcp, extra/airport, extra/alpha_flag, extra/bridge, extra/dim_arrow, extra/dive_flag, extra/fiducial, extra/fish, extra/half-box, extra/half-circle, extra/offbox_ne, extra/offbox_nw, extra/offbox_se, extra/offbox_sw, extra/pentagon, extra/ping, extra/ring, extra/simple_zia, extra/target, geology/circle_cross, geology/half-arrow_left, geology/half-arrow_right, geology/strike_box, geology/strike_circle, geology/strike_cleavage, geology/strike_half-bowtie, geology/strike_line, geology/strike_parallel, geology/strike_triangle, legend/area, legend/area_curved, legend/line, legend/line_crooked, n_arrows/basic_compass, n_arrows/fancy_compass, n_arrows/n_arrow1a, n_arrows/n_arrow1b, n_arrows/n_arrow2, n_arrows/n_arrow3, n_arrows/n_arrow4, n_arrows/n_arrow5, n_arrows/n_arrow6, n_arrows/n_arrow7a, n_arrows/n_arrow7b, n_arrows/n_arrow8a, n_arrows/n_arrow8b, n_arrows/n_arrow9</i> <br/> Default: <i>legend/area</i></dd> 
<dt><b>legend_title</b>=<i>string</i></dt> 
<dd>Thematic map title</dd> 
<dt><b>legendfile</b>=<i>name</i></dt> 
<dd>[DEPRECATED] Output legend file</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.vect.thematic</i> draws thematic choropleth vector maps based on an attribute column or an expression involving several columns. It takes a list of class <b>breaks</b> (excluding the minimum and maximum values) and a list of <b>colors</b> to apply to the classes (has to be the number of class breaks + 1).</p>
<p>Instead of a list of class breaks, the user can also chose a classification <b>algorithm</b> and a number of classes (<b>nbclasses</b>). See the <i>v.class</i> for more information on these different algorithms.</p> <h2>NOTES</h2>
<p>The <b>-l</b> flag instructs the module to print legend information in vector legend format as described in <i>d.legend.vect</i> to standard output for further use in graphical software. When combined with the verbose flag, the legend information will be extended with some additional statistical information. If the <b>-n</b> flag is set, the module will only print the legend information without drawing the map.</p>
<p>Option <b>legendfile</b>, is deprecated, instead use the GRASS_LEGEND_FILE environmental variable (see <i>d.legend.vect</i>) to save legend into a file. Flag <b>-e</b> is deprecated, instead use verbose flag.</p> <h2>EXAMPLES</h2> <h3>Thematic map with classes</h3>
<pre>d.vect.thematic -l map=communes3 column=pop \
  breaks=111393.250000,222785.500000,334177.750000 \
  colors=&quot;255:0:0,0:255:0,0:0:255,0,0,0&quot;
</pre> <h3>Thematic map with calculated class breaks</h3>
<p>The following example uses a calculated attribute (density = pop/area) and the standard deviation algorithm to calculate class breaks for 5 classes: <br/>
</p>
<pre>d.vect.thematic -l map=communes2 column=pop/area algorithm=std \
  nbclasses=5 colors=&quot;0:0:255,50:100:255,255:100:50,255:0:0,156:0:0&quot;
</pre> <h3>Thematic map with legend</h3>
<p>Example for the North Carolina sample dataset, colorizing basin polygons by average elevation and displaying school capacity: <br/>
</p>
<pre># create watersheds from elevation map
g.region raster=elevation
r.watershed elevation=elevation threshold=10000 basin=basins_10k
# convert raster to vector
r.to.vect input=basins_10k output=basins_10k type=area column=basin_num
# upload raster statistics to each polygon in vector map
v.rast.stats map=basins_10k raster=elevation column_prefix=elev
# open a graphical display
d.mon wx0
# draw thematic polygons and specify legend title
d.vect.thematic map=basins_10k column=elev_average algorithm=int \
  nclasses=5 colors=0:195:176,39:255:0,251:253:0,242:127:11,193:126:60 \
  legend_title=&quot;Average elevation (m)&quot;
# draw thematic points and specify legend title
d.vect.thematic map=schools_wake@PERMANENT column=CORECAPACI algorithm=std \
  nclasses=3 colors=149:203:255,45:143:240,0:81:161 icon=basic/circle size=15 \
  legend_title=&quot;School capacity&quot;
# and finally draw legend
d.legend.vect -b at=2,80 font=Sans symbol_size=25
</pre><p><i>Thematic map of average elevation and school capacity</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.class,</i> <i>d.legend.vect,</i> <i>d.vect,</i> <i>d.graph,</i> <i>v.univar</i> <i></i></p>
<p>Check also Python module from AddOns: <i>d.vect.thematic2</i></p> <h2>AUTHOR</h2>
<p>Moritz Lennert</p> <h2>SOURCE CODE</h2>
<p>Available at: d.vect.thematic source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
