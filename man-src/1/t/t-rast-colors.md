---
title: "t.rast.colors(1)"
name: "t-rast-colors"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-colors/"
description: "t.rast.colors – Creates/modifies the color table associated with each raster map of the space time raster dataset."
---

<p><i></i><b>t.rast.colors</b> - Creates/modifies the color table associated with each raster map of the space time raster dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, color table, raster, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.colors t.rast.colors --help t.rast.colors [-rwlngae] input=name [color=style] [raster=name] [raster_3d=name] [rules=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Remove existing color table</dd> 
<dt><b>-w</b></dt> 
<dd>Only write new color table if it does not already exist</dd> 
<dt><b>-l</b></dt> 
<dd>List available rules then exit</dd> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the input space time raster dataset</dd> 
<dt><b>color</b>=<i>style</i></dt> 
<dd>Name of color table (see r.color help) <br/> Options: <i>aspect, aspectcolr, bcyr, bgyr, blues, byg, byr, celsius, corine, curvature, differences, elevation, etopo2, evi, fahrenheit, forest_cover, gdd, grass, greens, grey, grey.eq, grey.log, grey1.0, grey255, gyr, haxby, inferno, kelvin, magma, ndvi, ndwi, nlcd, oranges, plasma, population, population_dens, precipitation, precipitation_daily, precipitation_monthly, rainbow, ramp, random, reds, roygbiv, rstcurv, ryb, ryg, sepia, slope, soilmoisture, srtm, srtm_percent, srtm_plus, terrain, viridis, water, wave</i> <br/> <b> aspect</b>: aspect oriented grey colors [range: map values] <br/> <b> aspectcolr</b>: aspect oriented rainbow colors [range: 0 to 360] <br/> <b> bcyr</b>: blue through cyan through yellow to red [range: map values] <br/> <b> bgyr</b>: blue through green through yellow to red [range: map values] <br/> <b> blues</b>: white to blue [range: map values] <br/> <b> byg</b>: blue through yellow to green [range: map values] <br/> <b> byr</b>: blue through yellow to red [range: map values] <br/> <b> celsius</b>: blue to red for degree Celsius temperature [range: -80 to 80] <br/> <b> corine</b>: EU Corine land cover colors [range: 111 to 995] <br/> <b> curvature</b>: for terrain curvatures (from v.surf.rst and r.slope.aspect) [range: map values] <br/> <b> differences</b>: differences oriented colors [range: map values] <br/> <b> elevation</b>: maps relative ranges of raster values to elevation color ramp [range: map values] <br/> <b> etopo2</b>: colors for ETOPO2 worldwide bathymetry/topography [range: -11000 to 8850] <br/> <b> evi</b>: enhanced vegetative index colors [range: -1 to 1] <br/> <b> fahrenheit</b>: blue to red for Fahrenheit temperature [range: -112 to 176] <br/> <b> forest_cover</b>: percentage of forest cover [range: 0 to 100] <br/> <b> gdd</b>: accumulated growing degree days [range: 0 to 6000] <br/> <b> grass</b>: GRASS green (perceptually uniform) [range: map values] <br/> <b> greens</b>: white to green [range: map values] <br/> <b> grey</b>: grey scale [range: map values] <br/> <b> grey.eq</b>: histogram-equalized grey scale [range: map values] <br/> <b> grey.log</b>: histogram logarithmic transformed grey scale [range: map values] <br/> <b> grey1.0</b>: grey scale for raster values between 0.0-1.0 [range: 0 to 1] <br/> <b> grey255</b>: grey scale for raster values between 0-255 [range: 0 to 255] <br/> <b> gyr</b>: green through yellow to red [range: map values] <br/> <b> haxby</b>: relative colors for bathymetry or topography [range: map values] <br/> <b> inferno</b>: perceptually uniform sequential color table inferno [range: map values] <br/> <b> kelvin</b>: blue to red for temperature in Kelvin scale [range: 193.15 to 353.15] <br/> <b> magma</b>: perceptually uniform sequential color table magma [range: map values] <br/> <b> ndvi</b>: Normalized Difference Vegetation Index colors [range: -1 to 1] <br/> <b> ndwi</b>: Normalized Difference Water Index colors [range: -200 to 200] <br/> <b> nlcd</b>: US National Land Cover Dataset colors [range: 0 to 95] <br/> <b> oranges</b>: white to orange [range: map values] <br/> <b> plasma</b>: perceptually uniform sequential color table plasma [range: map values] <br/> <b> population</b>: color table covering human population classification breaks [range: 0 to 2e+09] <br/> <b> population_dens</b>: color table covering human population density classification breaks [range: 0 to 1e+09] <br/> <b> precipitation</b>: precipitation color table (0..2000mm) [range: 0 to 7000] <br/> <b> precipitation_daily</b>: precipitation color table (0..1000mm) [range: 0 to 10000] <br/> <b> precipitation_monthly</b>: precipitation color table (0..1000mm) [range: 0 to 1000] <br/> <b> rainbow</b>: rainbow color table [range: map values] <br/> <b> ramp</b>: color ramp [range: map values] <br/> <b> random</b>: random color table [range: map values] <br/> <b> reds</b>: white to red [range: map values] <br/> <b> roygbiv</b>: [range: map values] <br/> <b> rstcurv</b>: terrain curvature (from r.resamp.rst) [range: map values] <br/> <b> ryb</b>: red through yellow to blue [range: map values] <br/> <b> ryg</b>: red through yellow to green [range: map values] <br/> <b> sepia</b>: yellowish-brown through to white [range: map values] <br/> <b> slope</b>: r.slope.aspect-type slope colors for raster values 0-90 [range: 0 to 90] <br/> <b> soilmoisture</b>: soilmoisture color table (0.0-1.0) [range: 0 to 1] <br/> <b> srtm</b>: color palette for Shuttle Radar Topography Mission elevation [range: -11000 to 8850] <br/> <b> srtm_percent</b>: color palette for Shuttle Radar Topography Mission using relative elevation [range: map values] <br/> <b> srtm_plus</b>: color palette for Shuttle Radar Topography Mission elevation (with seafloor colors) [range: -11000 to 8850] <br/> <b> terrain</b>: global elevation color table covering -11000 to +8850m [range: -11000 to 8850] <br/> <b> viridis</b>: perceptually uniform sequential color table viridis [range: map values] <br/> <b> water</b>: water depth [range: map values] <br/> <b> wave</b>: color wave [range: map values]</dd> 
<dt><b>raster</b>=<i>name</i></dt> 
<dd>Raster map from which to copy color table</dd> 
<dt><b>raster_3d</b>=<i>name</i></dt> 
<dd>3D raster map from which to copy color table</dd> 
<dt><b>rules</b>=<i>name</i></dt> 
<dd>Path to rules file</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast.colors</i> computes a color table based on all registered maps of a space time raster dataset and to assign this color table to each map. Hence the created color table reflects the data range of the space time raster dataset. This module is a simple wrapper around r.colors. All options of <i>r.colors</i> are supported. Internally a file with map names is created and passed to the <i>file</i> option of <i>r.colors</i>.</p>
<p>Please have a look at the r.colors manual page for further information.</p> <h2>EXAMPLE</h2>
<p>Set Celsius color table to monthly dataset <br/>
</p>
<pre>t.rast.colors input=tempmean_monthly color=celsius
r.colors.out map=2009_01_tempmean
-80 0:0:40
-40 91:10:168
-30 220:220:220
-25 91:50:128
-20 50:0:150
-15 4:25:130
-10 8:54:106
-8 4:20:150
-5 0:50:255
-2 8:10:118
-0.061449 8:113:155
0.013855 8:118:157
0.090594 8:123:158
0.168767 8:128:159
0.248375 8:133:159
0.329417 8:136:160
...
40.6976 183:163:163
41.0483 185:167:167
41.4004 188:170:171
41.754 190:174:174
42.109 191:178:178
42.4655 193:182:182
42.8233 195:185:185
43.1827 197:189:189
43.5434 199:192:193
43.9056 200:197:197
44.2692 202:200:201
44.6342 204:204:204
45.0007 206:206:206
80 155:10:155
nv 255:255:255
default 255:255:255
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.colors</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.colors source code (history)</p>
<p>Latest change: Monday Nov 03 07:16:48 2025 in commit: c96796774942e46bbababcd652d3986d4e295665</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
