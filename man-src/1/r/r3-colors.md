---
title: "r3.colors(1)"
name: "r3-colors"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-colors/"
description: "r3.colors – Creates/modifies the color table associated with a 3D raster map."
---

<p><i></i><b>r3.colors</b> - Creates/modifies the color table associated with a 3D raster map.</p> <h2>KEYWORDS</h2>
<p>raster3d, color table</p> <h2>SYNOPSIS</h2>
<p>r3.colors r3.colors --help r3.colors [-rwldngae] [map=name[,name,...]] [file=name] [color=style] [raster=name] [raster_3d=name] [rules=name] [offset=float] [scale=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of 3D raster map(s)</dd> 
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
<p><i>r3.colors</i> has exactly the same functionality as <i>r.colors</i> but for 3D raster maps. Please refer to <i>r.colors</i>.</p> <h2>EXAMPLES</h2>
<pre>r3.colors map=volume_1 color=gyr
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.colors,</i> <i>r.colors.out,</i> <i>r3.colors.out,</i> <i>v.colors,</i> <i>v.colors.out</i> <i></i></p>
<p>See also wiki page Color tables (from GRASS User Wiki)</p>
<p>ColorBrewer is an online tool designed to help people select good color schemes for maps and other graphics.</p> <h2>AUTHORS</h2>
<p>Michael Shapiro and David Johnson <br/> Support for 3D rasters by Soeren Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.colors source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:54:47 2026</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
