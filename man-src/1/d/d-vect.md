---
title: "d.vect(1)"
name: "d-vect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-vect/"
description: "d.vect – Displays user-specified vector map in the active graphics frame."
---

<p><i></i><b>d.vect</b> - Displays user-specified vector map in the active graphics frame.</p> <h2>KEYWORDS</h2>
<p>display, graphics, vector, level1</p> <h2>SYNOPSIS</h2>
<p>d.vect d.vect --help d.vect [-cirs] map=name [layer=string] display=string[,string,...] [type=string[,string,...]] [cats=range] [where=sql_query] [color=name] [fill_color=name] [rgb_column=name] [zcolor=style] [width=integer] [width_column=name] [width_scale=float] [icon=string] [size=float] [size_column=name] [rotation_column=name] [icon_area=string] [icon_line=string] [legend_label=string] [label_layer=string] [attribute_column=name] [label_color=name] [label_bgcolor=name] [label_bcolor=name] [label_size=integer] [font=string] [encoding=string] [xref=string] [yref=string] [minreg=float] [maxreg=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Random colors according to category number (or layer number if ’layer=-1’ is given)</dd> 
<dt><b>-i</b></dt> 
<dd>Use values from ’cats’ option as feature id</dd> 
<dt><b>-r</b></dt> 
<dd>Use square root of the value of size_column <br/> This makes circle areas proportionate to the size_column values instead of circle radius</dd> 
<dt><b>-s</b></dt> 
<dd>Do not show this layer in vector legend</dd> 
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
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>display</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Display <br/> Options: <i>shape, cat, topo, vert, dir, zcoor</i> <br/> Default: <i>shape</i> <br/> <b>shape</b>: Display geometry of features <br/> <b>cat</b>: Display category numbers of features <br/> <b>topo</b>: Display topology information (nodes, edges) <br/> <b>vert</b>: Display vertices of features <br/> <b>dir</b>: Display direction of linear features <br/> <b>zcoor</b>: Display z-coordinate of features (only for 3D vector maps)</dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area, face</i> <br/> Default: <i>point,line,area,face</i></dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>color</b>=<i>name</i></dt> 
<dd>Feature color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>0:29:57</i></dd> 
<dt><b>fill_color</b>=<i>name</i></dt> 
<dd>Area fill color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>0:103:204</i></dd> 
<dt><b>rgb_column</b>=<i>name</i></dt> 
<dd>Colorize features according to color definition column <br/> Color definition in R:G:B form</dd> 
<dt><b>zcolor</b>=<i>style</i></dt> 
<dd>Colorize point or area features according to z-coordinate <br/> Options: <i>aspect, aspectcolr, bcyr, bgyr, blues, byg, byr, celsius, corine, curvature, differences, elevation, etopo2, evi, fahrenheit, forest_cover, gdd, grass, greens, grey, grey.eq, grey.log, grey1.0, grey255, gyr, haxby, inferno, kelvin, magma, ndvi, ndwi, nlcd, oranges, plasma, population, population_dens, precipitation, precipitation_daily, precipitation_monthly, rainbow, ramp, random, reds, roygbiv, rstcurv, ryb, ryg, sepia, slope, soilmoisture, srtm, srtm_percent, srtm_plus, terrain, viridis, water, wave</i> <br/> <b> aspect</b>: aspect oriented grey colors [range: map values] <br/> <b> aspectcolr</b>: aspect oriented rainbow colors [range: 0 to 360] <br/> <b> bcyr</b>: blue through cyan through yellow to red [range: map values] <br/> <b> bgyr</b>: blue through green through yellow to red [range: map values] <br/> <b> blues</b>: white to blue [range: map values] <br/> <b> byg</b>: blue through yellow to green [range: map values] <br/> <b> byr</b>: blue through yellow to red [range: map values] <br/> <b> celsius</b>: blue to red for degree Celsius temperature [range: -80 to 80] <br/> <b> corine</b>: EU Corine land cover colors [range: 111 to 995] <br/> <b> curvature</b>: for terrain curvatures (from v.surf.rst and r.slope.aspect) [range: map values] <br/> <b> differences</b>: differences oriented colors [range: map values] <br/> <b> elevation</b>: maps relative ranges of raster values to elevation color ramp [range: map values] <br/> <b> etopo2</b>: colors for ETOPO2 worldwide bathymetry/topography [range: -11000 to 8850] <br/> <b> evi</b>: enhanced vegetative index colors [range: -1 to 1] <br/> <b> fahrenheit</b>: blue to red for Fahrenheit temperature [range: -112 to 176] <br/> <b> forest_cover</b>: percentage of forest cover [range: 0 to 100] <br/> <b> gdd</b>: accumulated growing degree days [range: 0 to 6000] <br/> <b> grass</b>: GRASS green (perceptually uniform) [range: map values] <br/> <b> greens</b>: white to green [range: map values] <br/> <b> grey</b>: grey scale [range: map values] <br/> <b> grey.eq</b>: histogram-equalized grey scale [range: map values] <br/> <b> grey.log</b>: histogram logarithmic transformed grey scale [range: map values] <br/> <b> grey1.0</b>: grey scale for raster values between 0.0-1.0 [range: 0 to 1] <br/> <b> grey255</b>: grey scale for raster values between 0-255 [range: 0 to 255] <br/> <b> gyr</b>: green through yellow to red [range: map values] <br/> <b> haxby</b>: relative colors for bathymetry or topography [range: map values] <br/> <b> inferno</b>: perceptually uniform sequential color table inferno [range: map values] <br/> <b> kelvin</b>: blue to red for temperature in Kelvin scale [range: 193.15 to 353.15] <br/> <b> magma</b>: perceptually uniform sequential color table magma [range: map values] <br/> <b> ndvi</b>: Normalized Difference Vegetation Index colors [range: -1 to 1] <br/> <b> ndwi</b>: Normalized Difference Water Index colors [range: -200 to 200] <br/> <b> nlcd</b>: US National Land Cover Dataset colors [range: 0 to 95] <br/> <b> oranges</b>: white to orange [range: map values] <br/> <b> plasma</b>: perceptually uniform sequential color table plasma [range: map values] <br/> <b> population</b>: color table covering human population classification breaks [range: 0 to 2e+09] <br/> <b> population_dens</b>: color table covering human population density classification breaks [range: 0 to 1e+09] <br/> <b> precipitation</b>: precipitation color table (0..2000mm) [range: 0 to 7000] <br/> <b> precipitation_daily</b>: precipitation color table (0..1000mm) [range: 0 to 10000] <br/> <b> precipitation_monthly</b>: precipitation color table (0..1000mm) [range: 0 to 1000] <br/> <b> rainbow</b>: rainbow color table [range: map values] <br/> <b> ramp</b>: color ramp [range: map values] <br/> <b> random</b>: random color table [range: map values] <br/> <b> reds</b>: white to red [range: map values] <br/> <b> roygbiv</b>: [range: map values] <br/> <b> rstcurv</b>: terrain curvature (from r.resamp.rst) [range: map values] <br/> <b> ryb</b>: red through yellow to blue [range: map values] <br/> <b> ryg</b>: red through yellow to green [range: map values] <br/> <b> sepia</b>: yellowish-brown through to white [range: map values] <br/> <b> slope</b>: r.slope.aspect-type slope colors for raster values 0-90 [range: 0 to 90] <br/> <b> soilmoisture</b>: soilmoisture color table (0.0-1.0) [range: 0 to 1] <br/> <b> srtm</b>: color palette for Shuttle Radar Topography Mission elevation [range: -11000 to 8850] <br/> <b> srtm_percent</b>: color palette for Shuttle Radar Topography Mission using relative elevation [range: map values] <br/> <b> srtm_plus</b>: color palette for Shuttle Radar Topography Mission elevation (with seafloor colors) [range: -11000 to 8850] <br/> <b> terrain</b>: global elevation color table covering -11000 to +8850m [range: -11000 to 8850] <br/> <b> viridis</b>: perceptually uniform sequential color table viridis [range: map values] <br/> <b> water</b>: water depth [range: map values] <br/> <b> wave</b>: color wave [range: map values]</dd> 
<dt><b>width</b>=<i>integer</i></dt> 
<dd>Line width <br/> Default: <i>0</i></dd> 
<dt><b>width_column</b>=<i>name</i></dt> 
<dd>Name of numeric column containing line width <br/> These values will be scaled by width_scale</dd> 
<dt><b>width_scale</b>=<i>float</i></dt> 
<dd>Scale factor for width_column <br/> Default: <i>1</i></dd> 
<dt><b>icon</b>=<i>string</i></dt> 
<dd>Point and centroid symbol <br/> Options: <i>basic/arrow, basic/arrow1, basic/arrow2, basic/arrow3, basic/box, basic/circle, basic/cross1, basic/cross2, basic/cross3, basic/diamond, basic/hexagon, basic/marker, basic/octagon, basic/pin, basic/pin_dot, basic/point, basic/pushpin, basic/star, basic/triangle, basic/x, demo/muchomurka, demo/smrk, extra/4pt_star, extra/adcp, extra/airport, extra/alpha_flag, extra/bridge, extra/dim_arrow, extra/dive_flag, extra/fiducial, extra/fish, extra/half-box, extra/half-circle, extra/offbox_ne, extra/offbox_nw, extra/offbox_se, extra/offbox_sw, extra/pentagon, extra/ping, extra/ring, extra/simple_zia, extra/target, geology/circle_cross, geology/half-arrow_left, geology/half-arrow_right, geology/strike_box, geology/strike_circle, geology/strike_cleavage, geology/strike_half-bowtie, geology/strike_line, geology/strike_parallel, geology/strike_triangle, legend/area, legend/area_curved, legend/line, legend/line_crooked, n_arrows/basic_compass, n_arrows/fancy_compass, n_arrows/n_arrow1a, n_arrows/n_arrow1b, n_arrows/n_arrow2, n_arrows/n_arrow3, n_arrows/n_arrow4, n_arrows/n_arrow5, n_arrows/n_arrow6, n_arrows/n_arrow7a, n_arrows/n_arrow7b, n_arrows/n_arrow8a, n_arrows/n_arrow8b, n_arrows/n_arrow9</i> <br/> Default: <i>basic/x</i></dd> 
<dt><b>size</b>=<i>float</i></dt> 
<dd>Symbol size <br/> When used with the size_column option this becomes the scale factor <br/> Default: <i>5</i></dd> 
<dt><b>size_column</b>=<i>name</i></dt> 
<dd>Name of numeric column containing symbol size</dd> 
<dt><b>rotation_column</b>=<i>name</i></dt> 
<dd>Name of numeric column containing symbol rotation angle <br/> Measured in degrees CCW from east</dd> 
<dt><b>icon_area</b>=<i>string</i></dt> 
<dd>Area/boundary symbol for legend <br/> Options: <i>basic/arrow, basic/arrow1, basic/arrow2, basic/arrow3, basic/box, basic/circle, basic/cross1, basic/cross2, basic/cross3, basic/diamond, basic/hexagon, basic/marker, basic/octagon, basic/pin, basic/pin_dot, basic/point, basic/pushpin, basic/star, basic/triangle, basic/x, demo/muchomurka, demo/smrk, extra/4pt_star, extra/adcp, extra/airport, extra/alpha_flag, extra/bridge, extra/dim_arrow, extra/dive_flag, extra/fiducial, extra/fish, extra/half-box, extra/half-circle, extra/offbox_ne, extra/offbox_nw, extra/offbox_se, extra/offbox_sw, extra/pentagon, extra/ping, extra/ring, extra/simple_zia, extra/target, geology/circle_cross, geology/half-arrow_left, geology/half-arrow_right, geology/strike_box, geology/strike_circle, geology/strike_cleavage, geology/strike_half-bowtie, geology/strike_line, geology/strike_parallel, geology/strike_triangle, legend/area, legend/area_curved, legend/line, legend/line_crooked, n_arrows/basic_compass, n_arrows/fancy_compass, n_arrows/n_arrow1a, n_arrows/n_arrow1b, n_arrows/n_arrow2, n_arrows/n_arrow3, n_arrows/n_arrow4, n_arrows/n_arrow5, n_arrows/n_arrow6, n_arrows/n_arrow7a, n_arrows/n_arrow7b, n_arrows/n_arrow8a, n_arrows/n_arrow8b, n_arrows/n_arrow9</i> <br/> Default: <i>legend/area</i></dd> 
<dt><b>icon_line</b>=<i>string</i></dt> 
<dd>Line symbol for legend <br/> Options: <i>basic/arrow, basic/arrow1, basic/arrow2, basic/arrow3, basic/box, basic/circle, basic/cross1, basic/cross2, basic/cross3, basic/diamond, basic/hexagon, basic/marker, basic/octagon, basic/pin, basic/pin_dot, basic/point, basic/pushpin, basic/star, basic/triangle, basic/x, demo/muchomurka, demo/smrk, extra/4pt_star, extra/adcp, extra/airport, extra/alpha_flag, extra/bridge, extra/dim_arrow, extra/dive_flag, extra/fiducial, extra/fish, extra/half-box, extra/half-circle, extra/offbox_ne, extra/offbox_nw, extra/offbox_se, extra/offbox_sw, extra/pentagon, extra/ping, extra/ring, extra/simple_zia, extra/target, geology/circle_cross, geology/half-arrow_left, geology/half-arrow_right, geology/strike_box, geology/strike_circle, geology/strike_cleavage, geology/strike_half-bowtie, geology/strike_line, geology/strike_parallel, geology/strike_triangle, legend/area, legend/area_curved, legend/line, legend/line_crooked, n_arrows/basic_compass, n_arrows/fancy_compass, n_arrows/n_arrow1a, n_arrows/n_arrow1b, n_arrows/n_arrow2, n_arrows/n_arrow3, n_arrows/n_arrow4, n_arrows/n_arrow5, n_arrows/n_arrow6, n_arrows/n_arrow7a, n_arrows/n_arrow7b, n_arrows/n_arrow8a, n_arrows/n_arrow8b, n_arrows/n_arrow9</i> <br/> Default: <i>legend/line</i></dd> 
<dt><b>legend_label</b>=<i>string</i></dt> 
<dd>Label to display after symbol in vector legend</dd> 
<dt><b>label_layer</b>=<i>string</i></dt> 
<dd>Layer number for labels (default: the given layer number) <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>attribute_column</b>=<i>name</i></dt> 
<dd>Name of column to be displayed as a label</dd> 
<dt><b>label_color</b>=<i>name</i></dt> 
<dd>Label color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>red</i></dd> 
<dt><b>label_bgcolor</b>=<i>name</i></dt> 
<dd>Label background color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>none</i></dd> 
<dt><b>label_bcolor</b>=<i>name</i></dt> 
<dd>Label border color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>none</i></dd> 
<dt><b>label_size</b>=<i>integer</i></dt> 
<dd>Label size (pixels) <br/> Default: <i>8</i></dd> 
<dt><b>font</b>=<i>string</i></dt> 
<dd>Font name</dd> 
<dt><b>encoding</b>=<i>string</i></dt> 
<dd>Text encoding</dd> 
<dt><b>xref</b>=<i>string</i></dt> 
<dd>Label horizontal justification <br/> Options: <i>left, center, right</i> <br/> Default: <i>left</i></dd> 
<dt><b>yref</b>=<i>string</i></dt> 
<dd>Label vertical justification <br/> Options: <i>top, center, bottom</i> <br/> Default: <i>center</i></dd> 
<dt><b>minreg</b>=<i>float</i></dt> 
<dd>Minimum region size (average from height and width) when map is displayed</dd> 
<dt><b>maxreg</b>=<i>float</i></dt> 
<dd>Maximum region size (average from height and width) when map is displayed</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.vect</i> displays vector maps in the active frame on the graphics monitor.</p> <h2>NOTES</h2>
<p><i>d.vect</i> can simply be used typing d.vect map=vector_map. There are a large variety of optional parameters which allow the user to specify vector type, colors, data fields, SQL queries, label size and justification, etc.</p>
<p>When <i>d.vect</i> is used with <b>where</b> parameter on MS Windows Command Prompt, it is important to use ˆ caret symbol for escaping special characters &lt; &gt; ( ) &amp; | , ; &quot;. <br/>
</p>
<pre>d.vect map=vector_map where=&quot;cat ˆ&gt; 10 AND cat ˆ&lt; 20&quot;
</pre>
<p>By default <i>d.vect</i> areas are filled with <b>fill_color</b> and outlined with <b>color</b>. Area outlines can be suppressed with <br/>
</p>
<pre>d.vect map=vector_map color=none
</pre><p>and areas can be made transparent with
</p><pre>d.vect map=vector_map fill_color=none
</pre>
<p>In order to display attributes in the map, <b>attribute_column</b> must be specified.</p>
<p>Feature colors may be specified by <i>v.colors</i> in a form of color table or in an attribute table column containing RRR:GGG:BBB values.</p>
<p>A table for a vector map might look like this: <br/>
</p>
<pre>db.select sql=&quot;select * from testisola&quot;
cat|label|GRASSRGB
0|no data|255:255:255
90|FRASSILONGO|23:245:67
104|LEVICO|23:145:67
139|PERGINE VALSUGANA|223:45:237
168|SANT’ORSOLA|223:45:67
190|TENNA|123:45:67
</pre>
<p>To add the GRASSRGB color column, use <i>v.db.addcolumn</i>: <br/>
</p>
<pre>v.db.addcolumn map=testisola columns=&quot;GRASSRGB varchar(11)&quot;
</pre>
<p>To add/change a color, use <i>v.db.update</i>: <br/>
</p>
<pre>v.db.update map=testisola column=GRASSRGB value=&quot;123:45:237&quot; where=&quot;cat=139&quot;
</pre>
<p>A much simpler method of color coding is by using the <b>-c</b> flag which displays vector elements of like category number with a random color.</p>
<p>This module can use FreeType/TrueType fonts if they have already been selected with <i>d.font</i>.</p>
<p>Parameter <b>width</b> is set by default to ’0’. XDRIVER specifies the precise behaviour for non-zero line width, but drivers have some freedom as to how zero-width lines are handled, so they can use the hardware’s &quot;thin line&quot; drawing primitive, if it has one. A width of zero can potentially result in significantly faster operation. On drivers where there is no such thing as a &quot;thin&quot; line, the driver will use a sensible default (which might not be the same as ’1’).</p> <h2>EXAMPLES</h2>
<p>Spearfish examples: <br/>
</p>
<pre># display roads with category numbers:
d.vect map=roads display=shape,cat label_color=green
# display randomly colorized soils map with attributes
d.vect -c map=soils attribute_column=label
# display randomly colorized selected vectors from soils map
d.vect -c map=soils where=&quot;label=’VBF’&quot; display=shape attribute_column=label
</pre>
<p>3D points, 3D lines and 3D polygons colorized according to z height (for 3D lines and polygons a z height is computed by a midpoint of line/area bounding box): <br/>
</p>
<pre>g.region raster=elevation.10m
r.random input=elevation.10m n=5000 vector=random3d -z
d.mon start=x0
# display as black points
d.vect map=random3d
# display 3D points colorized according to z height
d.vect map=random3d zcolor=gyr
# 3D contour lines
r.contour input=elevation.10m output=contour20m step=20
d.vect map=contour20m zcolor=gyr
# generate 3D triangles
v.delaunay input=random3d output=random3d_del
# display 3D polygons colorized according to z height
d.vect map=random3d_del type=area zcolor=gyr
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.colors,</i> <i>d.erase,</i> <i>d.rast,</i> <i>v.colors,</i> <i>v.db.addcolumn,</i> <i>v.db.update</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHORS</h2>
<p>CERL <br/> Radim Blazek, ITC-Irst, Trento, Italy <br/> Support for color tables by Martin Landa, Czech Technical University in Prague (8/2011) <br/> and many other GRASS developers</p> <h2>SOURCE CODE</h2>
<p>Available at: d.vect source code (history)</p>
<p>Latest change: Saturday Aug 09 12:50:00 2025 in commit: 1ccfa1e6cb078a19a188bef52cc155fc3d47aa06</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
