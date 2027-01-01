---
title: "r.colors(1)"
name: "r-colors"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-colors/"
description: "r.colors – Creates/modifies the color table associated with a raster map."
---

<p><i></i><b>r.colors</b> - Creates/modifies the color table associated with a raster map.</p> <h2>KEYWORDS</h2>
<p>raster, color table</p> <h2>SYNOPSIS</h2>
<p>r.colors r.colors --help r.colors [-rwldngae] [map=name[,name,...]] [file=name] [color=style] [raster=name] [raster_3d=name] [rules=name] [offset=float] [scale=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Remove existing color table</dd> 
<dt><b>-w</b></dt> 
<dd>Only write new color table if it does not already exist</dd> 
<dt><b>-l</b></dt> 
<dd>List available rules then exit</dd> 
<dt><b>-d</b></dt> 
<dd>List available rules with description then exit <br/> If a color rule is given, only this rule is listed</dd> 
<dt><b>-n</b></dt> 
<dd>Invert colors</dd> 
<dt><b>-g</b></dt> 
<dd>Logarithmic scaling</dd> 
<dt><b>-a</b></dt> 
<dd>Logarithmic-absolute scaling</dd> 
<dt><b>-e</b></dt> 
<dd>Histogram equalization</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of raster map(s)</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Input file with one map name per line <br/> Input map names can be defined in an input file in case a large amount of maps must be specified. This option is mutual exclusive to the map option.</dd> 
<dt><b>color</b>=<i>style</i></dt> 
<dd>Name of color table <br/> Options: <i>aspect, aspectcolr, bcyr, bgyr, blues, byg, byr, celsius, corine, curvature, differences, elevation, etopo2, evi, fahrenheit, forest_cover, gdd, grass, greens, grey, grey.eq, grey.log, grey1.0, grey255, gyr, haxby, inferno, kelvin, magma, ndvi, ndwi, nlcd, oranges, plasma, population, population_dens, precipitation, precipitation_daily, precipitation_monthly, rainbow, ramp, random, reds, roygbiv, rstcurv, ryb, ryg, sepia, slope, soilmoisture, srtm, srtm_percent, srtm_plus, terrain, viridis, water, wave</i> <br/> <b> aspect</b>: aspect oriented grey colors [range: map values] <br/> <b> aspectcolr</b>: aspect oriented rainbow colors [range: 0 to 360] <br/> <b> bcyr</b>: blue through cyan through yellow to red [range: map values] <br/> <b> bgyr</b>: blue through green through yellow to red [range: map values] <br/> <b> blues</b>: white to blue [range: map values] <br/> <b> byg</b>: blue through yellow to green [range: map values] <br/> <b> byr</b>: blue through yellow to red [range: map values] <br/> <b> celsius</b>: blue to red for degree Celsius temperature [range: -80 to 80] <br/> <b> corine</b>: EU Corine land cover colors [range: 111 to 995] <br/> <b> curvature</b>: for terrain curvatures (from v.surf.rst and r.slope.aspect) [range: map values] <br/> <b> differences</b>: differences oriented colors [range: map values] <br/> <b> elevation</b>: maps relative ranges of raster values to elevation color ramp [range: map values] <br/> <b> etopo2</b>: colors for ETOPO2 worldwide bathymetry/topography [range: -11000 to 8850] <br/> <b> evi</b>: enhanced vegetative index colors [range: -1 to 1] <br/> <b> fahrenheit</b>: blue to red for Fahrenheit temperature [range: -112 to 176] <br/> <b> forest_cover</b>: percentage of forest cover [range: 0 to 100] <br/> <b> gdd</b>: accumulated growing degree days [range: 0 to 6000] <br/> <b> grass</b>: GRASS green (perceptually uniform) [range: map values] <br/> <b> greens</b>: white to green [range: map values] <br/> <b> grey</b>: grey scale [range: map values] <br/> <b> grey.eq</b>: histogram-equalized grey scale [range: map values] <br/> <b> grey.log</b>: histogram logarithmic transformed grey scale [range: map values] <br/> <b> grey1.0</b>: grey scale for raster values between 0.0-1.0 [range: 0 to 1] <br/> <b> grey255</b>: grey scale for raster values between 0-255 [range: 0 to 255] <br/> <b> gyr</b>: green through yellow to red [range: map values] <br/> <b> haxby</b>: relative colors for bathymetry or topography [range: map values] <br/> <b> inferno</b>: perceptually uniform sequential color table inferno [range: map values] <br/> <b> kelvin</b>: blue to red for temperature in Kelvin scale [range: 193.15 to 353.15] <br/> <b> magma</b>: perceptually uniform sequential color table magma [range: map values] <br/> <b> ndvi</b>: Normalized Difference Vegetation Index colors [range: -1 to 1] <br/> <b> ndwi</b>: Normalized Difference Water Index colors [range: -200 to 200] <br/> <b> nlcd</b>: US National Land Cover Dataset colors [range: 0 to 95] <br/> <b> oranges</b>: white to orange [range: map values] <br/> <b> plasma</b>: perceptually uniform sequential color table plasma [range: map values] <br/> <b> population</b>: color table covering human population classification breaks [range: 0 to 2e+09] <br/> <b> population_dens</b>: color table covering human population density classification breaks [range: 0 to 1e+09] <br/> <b> precipitation</b>: precipitation color table (0..2000mm) [range: 0 to 7000] <br/> <b> precipitation_daily</b>: precipitation color table (0..1000mm) [range: 0 to 10000] <br/> <b> precipitation_monthly</b>: precipitation color table (0..1000mm) [range: 0 to 1000] <br/> <b> rainbow</b>: rainbow color table [range: map values] <br/> <b> ramp</b>: color ramp [range: map values] <br/> <b> random</b>: random color table [range: map values] <br/> <b> reds</b>: white to red [range: map values] <br/> <b> roygbiv</b>: [range: map values] <br/> <b> rstcurv</b>: terrain curvature (from r.resamp.rst) [range: map values] <br/> <b> ryb</b>: red through yellow to blue [range: map values] <br/> <b> ryg</b>: red through yellow to green [range: map values] <br/> <b> sepia</b>: yellowish-brown through to white [range: map values] <br/> <b> slope</b>: r.slope.aspect-type slope colors for raster values 0-90 [range: 0 to 90] <br/> <b> soilmoisture</b>: soilmoisture color table (0.0-1.0) [range: 0 to 1] <br/> <b> srtm</b>: color palette for Shuttle Radar Topography Mission elevation [range: -11000 to 8850] <br/> <b> srtm_percent</b>: color palette for Shuttle Radar Topography Mission using relative elevation [range: map values] <br/> <b> srtm_plus</b>: color palette for Shuttle Radar Topography Mission elevation (with seafloor colors) [range: -11000 to 8850] <br/> <b> terrain</b>: global elevation color table covering -11000 to +8850m [range: -11000 to 8850] <br/> <b> viridis</b>: perceptually uniform sequential color table viridis [range: map values] <br/> <b> water</b>: water depth [range: map values] <br/> <b> wave</b>: color wave [range: map values]</dd> 
<dt><b>raster</b>=<i>name</i></dt> 
<dd>Raster map from which to copy color table</dd> 
<dt><b>raster_3d</b>=<i>name</i></dt> 
<dd>3D raster map from which to copy color table</dd> 
<dt><b>rules</b>=<i>name</i></dt> 
<dd>Path to rules file <br/> &quot;-&quot; to read rules from stdin</dd> 
<dt><b>offset</b>=<i>float</i></dt> 
<dd>Offset for color rule values <br/> New value = (old value + offset) * scale <br/> Default: <i>0</i></dd> 
<dt><b>scale</b>=<i>float</i></dt> 
<dd>Scale for color rule values <br/> New value = (old value + offset) * scale <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.colors</i> allows the user to create and/or modify the color table for a raster map or several raster maps at once. The raster maps (specified on the command line by <b>map</b> or as <b>file</b> using an input file with one map name per line) must exist in the user’s current mapset search path.</p>
<p>The <b>raster</b> option allows user to specify a raster map <i>name</i> from which to copy the color map.</p>
<p>The <b>raster_3d</b> option allows user to specify a 3D raster map <i>name</i> from which to copy the color map.</p>
<p>The <b>-e</b> flag equalizes the original raster’s color table. It can preclude the need for <i>grey.eq</i> rule, when used as <b>-e color=</b><i>grey</i>. Note however, that this will not yield a color table identical to <i>color=grey.eq</i>, because <i>grey.eq</i> scales the fraction by 256 to get a grey level, while <b>-e</b> uses it to interpolate the original color table. If the original color table is a 0-255 grey scale, <b>-e</b> is effectively scaling the fraction by 255. Different algorithms are used. <b>-e</b> is designed to work with any color table, both the floating point and the integer raster maps.</p>
<p>The <b>-g</b> flag divides the raster’s grey value range into 100 logarithmically equal steps (where &quot;step&quot; is a rule with the same grey level for the start and end points). It can preclude the need for <i>grey.log</i> rule, when used as <b>-g</b> <b>color=</b><i>grey</i>. Note however, that this will not yield a color table identical to <i>color=grey.log</i>. Different algorithms are used. Unlike <b>color=</b><i>grey.log</i>, <b>-g</b> is designed to work with both floating point and integer rasters, without performance issues with large datasets, of any original color table. Logarithmic scaling doesn’t work on negative values. In the case when the value range includes zero, there’s no realistic solution.</p>
<p>The <b>-e</b> and <b>-g</b> flags are not mutually exclusive.</p>
<p><b>offset</b> and <b>scale</b> modify color rules to match the values of a raster map using the formula <i>new_value = (old_value +</i> <i>offset) x scale</i>. For example, if the units of a raster map are Kelvin x 50, the color rules <i>celsius</i> can be applied with <i>offset=273.15</i> and <i>scale=50</i>.</p>
<p>If the user specifies the <b>-w</b> flag, the current color table file for the input map will not be overwritten. This means that the color table is created only if the <i>map</i> does not already have a color table. If this option is not specified, the color table will be created if one does not exist, or modified if it does.</p>
<p>Color table types <i>aspect, grey, grey.eq</i> (histogram-equalized grey scale), <i>byg</i> (blue-yellow-green), <i>byr</i> (blue-yellow-red), <i>gyr</i> (green-yellow-red), <i>rainbow, ramp,</i> <i>ryg</i> (red-yellow-green), <i>random</i>, and <i>wave</i> are pre-defined color tables that <i>r.colors</i> knows how to create without any further input.</p>
<p>In case several input raster maps are provided the range (min, max) of all maps will be used for color table creation. Hence the created color table will span from the smallest minimum to the largest maximum value of all input raster maps and will be applied to all input raster maps.</p>
<p>In general, tables which associate colors with percentages (aspect, bcyr, byg, byr, elevation, grey, gyr, rainbow, ramp, ryb, ryg and wave) can be applied to any data, while those which use absolute values (aspectcolr, curvature, etopo2, evi, ndvi, population, slope, srtm, and terrain) only make sense for data with certain ranges. One can get a rough idea of the applicability of a colour table by reading the corresponding rules file ($GISBASE/etc/colors/&lt;name&gt;). For example the <i>slope</i> rule is defined as: <br/>
</p>
<pre>0  255:255:255
2  255:255:0
5  0:255:0
10 0:255 255
15 0:0:255
30 255:0:255
50 255:0:0
90 0:0:0
</pre>
<p>This is designed for the slope map generated by <i>r.slope.aspect</i>, where the value is a slope angle between 0 and 90 degrees.</p>
<p>Similarly, the <i>aspectcolr</i> rule: <br/>
</p>
<pre>0 white
1 yellow
90 green
180 cyan
270 red
360 yellow
</pre>
<p>is designed for the aspect maps produced by <i>r.slope.aspect</i>, where the value is a heading between 0 and 360 degrees.</p>
<p>The <b>rules</b> color table type will cause <i>r.colors</i> to read color table specifications from standard input (stdin) and will build the color table accordingly.</p>
<p>Using color table type <b>rules</b>, there are two ways to build a color table: by category values and by &quot;percent&quot; values.</p>
<p>To build a color table by category values’ indices, the user should determine the range of category values in the raster map with which the color table will be used. Specific category values will then be associated with specific colors. Note that a color does not have to be assigned for every valid category value because <i>r.colors</i> will interpolate a color ramp to fill in where color specification rules have been left out. The format of such a specification is as follows: <br/>
</p>
<pre>category_value color_name
category_value color_name
.. ..
.. ..
category_value color_name
end
</pre>
<p>Each category value must be valid for the raster map, category values must be in ascending order and only use standard GRASS color names (aqua, black, blue, brown, cyan, gray, green, grey, indigo, magenta, orange, purple, red, violet, white, yellow).</p>
<p>Colors can also be specified by color numbers each in the range 0-255. The format of a category value color table specification using color numbers instead of color names is as follows: <br/>
</p>
<pre>category_value red_number:green_number:blue_number
category_value red_number:green_number:blue_number
.. .. .. ..
.. .. .. ..
category_value red_number:green_number:blue_number
end
</pre>
<p>Specifying a color table by &quot;percent&quot; values allows one to treat a color table as if it were numbered from 0 to 100. The format of a &quot;percent&quot; value color table specification is the same as for a category value color specification, except that the category values are replaced by &quot;percent&quot; values, each from 0-100, in ascending order. The format is as follows: <br/>
</p>
<pre>percent_value% color_name
percent_value% color_name
.. ..
.. ..
percent_value% color_name
end
</pre>
<p>Using &quot;percent&quot; value color table specification rules, colors can also be specified by color numbers each in the range 0-255. The format of a percent value color table specification using color numbers instead of color names is as follows: <br/>
</p>
<pre>percent_value% red_number:green_number:blue_number
percent_value% red_number:green_number:blue_number
.. .. .. ..
.. .. .. ..
percent_value% red_number:green_number:blue_number
end
</pre>
<p>Note that you can also mix these two methods of color table specification; for example: <br/>
</p>
<pre>0 black
10% yellow
78 blue
100% 0:255:230
end
</pre>
<p>To set the NULL (no data) color, use the &quot;nv&quot; (null values) parameter: <br/>
</p>
<pre>0 black
10% yellow
nv white
end
</pre>
<p>To set the color to used for undefined values (beyond the range of the color rules) use the &quot;default&quot; parameter: <br/>
</p>
<pre>0 red
1 blue
default grey
end
</pre> <h2>NOTES</h2>
<p>All color tables are stored in $GISBASE/etc/colors/. Further user-defined color tables can also be stored in this directory for access from the <i>color</i> parameter or in a user defined directory. See also <i>r.colors.out</i> for printing color tables easily to the terminal.</p>
<p>The color table assigned to a raster map is stored in $GISDBASE/location/mapset/colr/.</p> <h2>EXAMPLES</h2>
<p>The below example shows how you can specify colors for a three category map, assigning red to category 1, green to category 2, and blue to category 3. Start by using a text editor to create the following rules specification file (save it with the name <i>rules.file</i>): <br/>
</p>
<pre>1 red
2 green
3 blue
end
</pre>
<p>The color table can then by assigned to map <i>threecats</i> by the following GRASS commands (two ways are available): <br/>
</p>
<pre># read input from stdin
cat rules.file | r.colors map=threecats rules=-
# read directly from file
r.colors map=threecats rules=rules.file
</pre>
<p>To create a natural looking lookup table (LUT) for true map layer <i>elevation</i>, use the following rules specification file. It will assign light green shades to the lower elevations (first 20% of the LUT), and then darker greens (next 15%, and next 20%) and light browns (next 20%) for middle elevations, and darker browns (next 15%) for higher elevations, and finally yellow for the highest peaks (last 10% of LUT). <br/>
</p>
<pre>0% 0:230:0
20% 0:160:0
35% 50:130:0
55% 120:100:30
75% 120:130:40
90% 170:160:50
100% 255:255:100
</pre>
<p>To invert the current rules: <br/>
</p>
<pre>r.colors map=current_raster -n rast=current_raster
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.colortable,</i> <i>d.histogram,</i> <i>d.legend,</i> <i>r.colors.out</i> <i>r.colors.stddev,</i> <i>r.support,</i> <i>r.univar,</i> <i>v.colors,</i> <i>v.colors.out,</i> <i>r3.colors,</i> <i>r3.colors.out</i> <i></i></p>
<p>See also wiki page Color tables (from GRASS User Wiki)</p>
<p>ColorBrewer is an online tool designed to help people select good color schemes for maps and other graphics.</p> <h2>AUTHORS</h2>
<p>Michael Shapiro and David Johnson <br/> Support for 3D rasters by Soeren Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r.colors source code (history)</p>
<p>Latest change: Thursday Oct 09 18:01:34 2025 in commit: c32823cbb080d14d419b2f734087c7ba396b3e2c</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
