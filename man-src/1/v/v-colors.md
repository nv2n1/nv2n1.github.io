---
title: "v.colors(1)"
name: "v-colors"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-colors/"
description: "v.colors – Creates/modifies the color table associated with a vector map."
---

<p><i></i><b>v.colors</b> - Creates/modifies the color table associated with a vector map.</p> <h2>KEYWORDS</h2>
<p>vector, color table</p> <h2>SYNOPSIS</h2>
<p>v.colors v.colors --help v.colors [-rwldngac] map=name [layer=string] use=string [column=name] [range=min,max] [color=style] [raster=name] [raster_3d=name] [rules=name] [rgb_column=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>-c</b></dt> 
<dd>Convert color rules from RGB values to color table <br/> Option ’rgb_column’ with valid RGB values required</dd> 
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
<dt><b>use</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Source values <br/> Options: <i>attr, cat, z</i> <br/> Default: <i>cat</i> <br/> <b>attr</b>: read values from attribute table (requires &lt;column&gt; option) <br/> <b>cat</b>: use category values <br/> <b>z</b>: use z coordinate (3D points or centroids only)</dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>Name of column containing numeric data <br/> Required for use=attr</dd> 
<dt><b>range</b>=<i>min,max</i></dt> 
<dd>Manually set range (refers to ’column’ option) <br/> Ignored when ’rules’ given</dd> 
<dt><b>color</b>=<i>style</i></dt> 
<dd>Name of color table <br/> Options: <i>aspect, aspectcolr, bcyr, bgyr, blues, byg, byr, celsius, corine, curvature, differences, elevation, etopo2, evi, fahrenheit, forest_cover, gdd, grass, greens, grey, grey.eq, grey.log, grey1.0, grey255, gyr, haxby, inferno, kelvin, magma, ndvi, ndwi, nlcd, oranges, plasma, population, population_dens, precipitation, precipitation_daily, precipitation_monthly, rainbow, ramp, random, reds, roygbiv, rstcurv, ryb, ryg, sepia, slope, soilmoisture, srtm, srtm_percent, srtm_plus, terrain, viridis, water, wave</i> <br/> <b> aspect</b>: aspect oriented grey colors [range: map values] <br/> <b> aspectcolr</b>: aspect oriented rainbow colors [range: 0 to 360] <br/> <b> bcyr</b>: blue through cyan through yellow to red [range: map values] <br/> <b> bgyr</b>: blue through green through yellow to red [range: map values] <br/> <b> blues</b>: white to blue [range: map values] <br/> <b> byg</b>: blue through yellow to green [range: map values] <br/> <b> byr</b>: blue through yellow to red [range: map values] <br/> <b> celsius</b>: blue to red for degree Celsius temperature [range: -80 to 80] <br/> <b> corine</b>: EU Corine land cover colors [range: 111 to 995] <br/> <b> curvature</b>: for terrain curvatures (from v.surf.rst and r.slope.aspect) [range: map values] <br/> <b> differences</b>: differences oriented colors [range: map values] <br/> <b> elevation</b>: maps relative ranges of raster values to elevation color ramp [range: map values] <br/> <b> etopo2</b>: colors for ETOPO2 worldwide bathymetry/topography [range: -11000 to 8850] <br/> <b> evi</b>: enhanced vegetative index colors [range: -1 to 1] <br/> <b> fahrenheit</b>: blue to red for Fahrenheit temperature [range: -112 to 176] <br/> <b> forest_cover</b>: percentage of forest cover [range: 0 to 100] <br/> <b> gdd</b>: accumulated growing degree days [range: 0 to 6000] <br/> <b> grass</b>: GRASS green (perceptually uniform) [range: map values] <br/> <b> greens</b>: white to green [range: map values] <br/> <b> grey</b>: grey scale [range: map values] <br/> <b> grey.eq</b>: histogram-equalized grey scale [range: map values] <br/> <b> grey.log</b>: histogram logarithmic transformed grey scale [range: map values] <br/> <b> grey1.0</b>: grey scale for raster values between 0.0-1.0 [range: 0 to 1] <br/> <b> grey255</b>: grey scale for raster values between 0-255 [range: 0 to 255] <br/> <b> gyr</b>: green through yellow to red [range: map values] <br/> <b> haxby</b>: relative colors for bathymetry or topography [range: map values] <br/> <b> inferno</b>: perceptually uniform sequential color table inferno [range: map values] <br/> <b> kelvin</b>: blue to red for temperature in Kelvin scale [range: 193.15 to 353.15] <br/> <b> magma</b>: perceptually uniform sequential color table magma [range: map values] <br/> <b> ndvi</b>: Normalized Difference Vegetation Index colors [range: -1 to 1] <br/> <b> ndwi</b>: Normalized Difference Water Index colors [range: -200 to 200] <br/> <b> nlcd</b>: US National Land Cover Dataset colors [range: 0 to 95] <br/> <b> oranges</b>: white to orange [range: map values] <br/> <b> plasma</b>: perceptually uniform sequential color table plasma [range: map values] <br/> <b> population</b>: color table covering human population classification breaks [range: 0 to 2e+09] <br/> <b> population_dens</b>: color table covering human population density classification breaks [range: 0 to 1e+09] <br/> <b> precipitation</b>: precipitation color table (0..2000mm) [range: 0 to 7000] <br/> <b> precipitation_daily</b>: precipitation color table (0..1000mm) [range: 0 to 10000] <br/> <b> precipitation_monthly</b>: precipitation color table (0..1000mm) [range: 0 to 1000] <br/> <b> rainbow</b>: rainbow color table [range: map values] <br/> <b> ramp</b>: color ramp [range: map values] <br/> <b> random</b>: random color table [range: map values] <br/> <b> reds</b>: white to red [range: map values] <br/> <b> roygbiv</b>: [range: map values] <br/> <b> rstcurv</b>: terrain curvature (from r.resamp.rst) [range: map values] <br/> <b> ryb</b>: red through yellow to blue [range: map values] <br/> <b> ryg</b>: red through yellow to green [range: map values] <br/> <b> sepia</b>: yellowish-brown through to white [range: map values] <br/> <b> slope</b>: r.slope.aspect-type slope colors for raster values 0-90 [range: 0 to 90] <br/> <b> soilmoisture</b>: soilmoisture color table (0.0-1.0) [range: 0 to 1] <br/> <b> srtm</b>: color palette for Shuttle Radar Topography Mission elevation [range: -11000 to 8850] <br/> <b> srtm_percent</b>: color palette for Shuttle Radar Topography Mission using relative elevation [range: map values] <br/> <b> srtm_plus</b>: color palette for Shuttle Radar Topography Mission elevation (with seafloor colors) [range: -11000 to 8850] <br/> <b> terrain</b>: global elevation color table covering -11000 to +8850m [range: -11000 to 8850] <br/> <b> viridis</b>: perceptually uniform sequential color table viridis [range: map values] <br/> <b> water</b>: water depth [range: map values] <br/> <b> wave</b>: color wave [range: map values]</dd> 
<dt><b>raster</b>=<i>name</i></dt> 
<dd>Raster map from which to copy color table</dd> 
<dt><b>raster_3d</b>=<i>name</i></dt> 
<dd>3D raster map from which to copy color table</dd> 
<dt><b>rules</b>=<i>name</i></dt> 
<dd>Path to rules file</dd> 
<dt><b>rgb_column</b>=<i>name</i></dt> 
<dd>Name of color column to populate RGB values <br/> If not given writes color table</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.colors</i> allows creating or modifying color table associated with a vector map similarly to <i>r.colors</i> for raster maps.</p>
<p>Color rules are built from features category values (<b>use=cat</b>) or numeric data column (<b>use=attr</b>) defined by <b>column</b> option. For 3D vector maps is allowed to define color rules based on points or centroids z-coordinate (<b>use=z</b>). 3D vector lines are not supported.</p>
<p>The <b>raster</b> option allows user to specify a raster map from which to copy the color table, similarly <b>raster_3d</b> option for 3D raster map. Without <b>use=attr</b> and <b>column</b> options, raster values will be matched with categories. Use these two options to transfer raster colors to vector attributes.</p>
<p>The <b>rules</b> color table type will cause <i>v.colors</i> to read color table specifications from given file and will build the color table accordingly. See <i>r.colors</i> manual page for details.</p>
<p>If the user specifies the <b>-w</b> flag, the current color table file for the input map will not be overwritten. This means that the color table is created only if the vector map does not already have a color table. If this option is not specified, the color table will be created if one does not exist, or modified if it does.</p>
<p>Alternatively the color rules can be stored in a string column (<b>rgb_column</b>) by saving the RRR:GGG:BBB values suitable for use with <i>d.vect</i>.</p> <h2>NOTES</h2>
<p>For vector maps with a large number of features it’s more convenient to store color rules in an attribute column (given by <b>rgb_column</b>) rather then in a color table file. Reading color tables with more then 1000 items is slow.</p> <h2>EXAMPLES</h2> <h3>Define color table based on categories</h3>
<p>Define color table wave based on categories from layer 1 <br/>
</p>
<pre>v.colors map=soils_general layer=1 color=wave
</pre> <h3>Define color table based on attribute values</h3>
<p>Define color table ryg based on values from attribute column AREA. Attribute table is linked to layer 1. <br/>
</p>
<pre>v.to.db map=soils_general layer=1 option=area column=AREA
v.colors map=soils_general layer=1 color=wave use=attr column=AREA
</pre> <h3>Define color table stored as RGB values in attribute table</h3>
<p>Write color values to the attribute table (column GRASSRGB) instead of creating color table. <br/>
</p>
<pre>v.colors map=soils_general layer=1 color=wave use=attr column=AREA rgb_column=GRASSRGB
# See some GRASSRGB values:
v.db.select map=soils_general where=&quot;cat &lt; 4&quot;
cat|OBJECTID|AREA|PERIMETER|GSLNC250_|GSLNC250_I|GSL_NAME|GRASSRGB
1|1|0|164616.125|2|1|NC113|212:42:127
2|2|0|30785.529297|3|2|NC096|212:42:127
3|3|0|87572.882812|4|3|NC097|212:42:127
</pre> <h3>Convert RGB attribute values into color table</h3>
<p>Convert existing RGB values to color table rules. <br/>
</p>
<pre>v.colors -c map=soils_general rgb_column=GRASSRGB
</pre>
<p>Note that in this case the vector map has a proper color table assigned (check by <i>v.colors.out</i>) together with GRASSRGB attribute column. Also note that color table is preferred over RGB values stored in attribute table.</p> <h3>Transfer raster colors to vector</h3>
<pre># create an example raster from census blocks (10m pixel resolution)
g.region vector=censusblk_swwake res=10 -ap
v.to.rast input=censusblk_swwake use=attr attribute_column=TOTAL_POP output=censusblk_swwake_total_pop
r.colors -e map=censusblk_swwake_total_pop color=blues
# transfer raster colors to vector attributes (raster values to attributes)
r.colors.out map=censusblk_swwake_total_pop rules=- | v.colors map=censusblk_swwake use=attr column=TOTAL_POP rules=-
# equivalent, but simpler
v.colors map=censusblk_swwake use=attr column=TOTAL_POP raster=censusblk_swwake_total_pop
# transfer raster colors to vector categories (raster values to categories)
v.colors map=censusblk_swwake raster=censusblk_swwake_total_pop
</pre> <h3>Remove existing color table</h3>
<p>Existing color table can be removed by <b>-r</b> flag. <br/>
</p>
<pre>v.colors -r map=soils_general
</pre>
<p>Before removing color table you can store color rules to the file by <i>v.colors.out</i> and later to assign by <b>rules</b> option. <br/>
</p>
<pre>v.colors.out map=soils_general rules=soils.colr
v.colors map=soils_general rules=soils.colr
</pre>
<p>To drop RGB column use <i>v.db.dropcolumn</i>. <br/>
</p>
<pre>v.db.dropcolumn map=soils_general column=GRASSRGB
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.vect,</i> <i>r.colors,</i> <i>r.colors.out,</i> <i>r3.colors,</i> <i>r3.colors.out,</i> <i>v.colors.out</i> <i></i></p>
<p>See also wiki page Color tables (from GRASS User Wiki)</p>
<p>ColorBrewer is an online tool designed to help people select good color schemes for maps and other graphics.</p> <h2>AUTHORS</h2>
<p>Martin Landa, OSGeoREL, Czech Technical University in Prague, Czech Republic <br/> Huidae Cho</p> <h2>SOURCE CODE</h2>
<p>Available at: v.colors source code (history)</p>
<p>Latest change: Thursday Oct 23 20:57:28 2025 in commit: 938e5b09359caaeb9cfd62cb2c7e847218001627</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
