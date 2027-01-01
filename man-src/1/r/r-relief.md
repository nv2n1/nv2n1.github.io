---
title: "r.relief(1)"
name: "r-relief"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-relief/"
description: "r.relief – Creates shaded relief map from an elevation map (DEM)."
---

<p><i></i><b>r.relief</b> - Creates shaded relief map from an elevation map (DEM).</p> <h2>KEYWORDS</h2>
<p>raster, elevation, relief, terrain, hillshade</p> <h2>SYNOPSIS</h2>
<p>r.relief r.relief --help r.relief input=name output=name [altitude=float] [azimuth=float] [zscale=float] [scale=float] [units=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input raster (typically elevation) map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output shaded relief map</dd> 
<dt><b>altitude</b>=<i>float</i></dt> 
<dd>Altitude of the sun in degrees above the horizon <br/> Options: <i>0-90</i> <br/> Default: <i>30</i></dd> 
<dt><b>azimuth</b>=<i>float</i></dt> 
<dd>Azimuth of the sun in degrees to the east of north <br/> Options: <i>0-360</i> <br/> Default: <i>270</i></dd> 
<dt><b>zscale</b>=<i>float</i></dt> 
<dd>Factor for exaggerating relief <br/> Default: <i>1</i></dd> 
<dt><b>scale</b>=<i>float</i></dt> 
<dd>Scale factor for converting meters to elevation units <br/> Default: <i>1</i></dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Elevation units (overrides scale factor) <br/> Options: <i>intl, survey</i> <br/> <b>intl</b>: international feet <br/> <b>survey</b>: survey feet</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.relief</i> creates a raster shaded relief map based on current resolution settings and on sun altitude, azimuth, and z-exaggeration values entered by the user.</p>
<p>The parameters controlling the shading are:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>An <b>input</b> raster map to provide elevation values for the shaded relief map. Typically, this would be a map layer of elevation; however, any raster map layer can be named.</dd> 
<dt><b>2</b></dt> 
<dd>The <b>altitude</b> of the sun in degrees above the horizon (a value between 0 and 90 degrees).</dd> 
<dt><b>3</b></dt> 
<dd>The <b>azimuth</b> of the sun in degrees to the east of north (a value between 0 and 360 degrees; clockwise from north)</dd> 
<dt><b>4</b></dt> 
<dd>The scaling parameter, which compensates for a different horizontal <b>scale</b> than vertical scale. If <b>scale</b> is a number, then the ewres and nsres are multiplied by that scale to calculate the shading. (Default=1.0 for equivalent horizontal and vertical scales.)</dd> 
<dt><b>5</b></dt> 
<dd>The <b>zscale</b> exaggeration factor that changes the apparent relief for the shaded relief map. This can be any positive (or negative) floating point value. (default=1.0)</dd> 
<dt><b>6</b></dt> 
<dd>Horizontal distances are calculated in meters, using geodesic distances for a latitude-longitude projection. With an elevation map measured in feet, the <b>units</b> option can be set to automatically convert meters to international feet (0.3048 meters = 1 foot) or survey feet (1200 / 3937 meters = 1 foot). The <b>units</b> parameter overrides the <b>scale</b> parameter.</dd>
</dl>
<p><i>r.relief</i> assigns a grey-scale color table to the new shaded relief map.</p> <h2>NOTES</h2>
<p>To visually improve the result of shade maps from low resolution elevation models, use <i>r.resamp.interp</i> with bilinear or bicubic method to resample the DEM at higher resolution. <i>r.relief</i> is then run on the resampled DEM.</p>
<p>The current mask is ignored.</p> <h2>EXAMPLES</h2> <h3>Shaded relief map</h3>
<p>In this example, the aspect map in the North Carolina sample dataset is used to hillshade the elevation map: <br/>
</p>
<pre>g.region raster=elevation -p
r.relief input=elevation output=elevation_shade
</pre><p><i>r.relief: shaded elevation map (subset)</i></p> <h3>Colorizing a shaded relief map</h3>
<p>Color can be added later using <i>r.shade</i> or <i>d.shade</i>: <br/>
</p>
<pre>r.shade shade=elevation_shade color=elevation output=elevation_shaded
</pre> <h3>Using the scale factor in Latitude-Longitude</h3>
<p>In Latitude-Longitude coordinate reference systems (or other non-metric systems), the <i>scale</i> factor has to be used: <br/>
</p>
<pre># Latitude-Longitude example
g.region raster=srtm -p
r.relief input=srtm output=srtm_shaded scale=111120
</pre> <h3>Exporting shaded relief maps to GeoTIFF</h3>
<p>The data range of shaded relief maps usually does not permit exporting the map to GeoTIFF format along with its associated color table due to limitations in the GeoTIFF format.</p>
<p>The most simple way to export it while even reducing the file size is to export as palette byte map. This requires a conversion done in <i>r.mapcalc</i>, using the # operator to convert map category values to their grey scale equivalents: <br/>
</p>
<pre># using the map created above
# create new map from map category values
r.mapcalc expression=&quot;elevation_shade_byte = #elevation_shade&quot;
# verify data range
r.info elevation_shade_byte
# assign grey color table
r.colors elevation_shade_byte color=grey
# export (optionally: createopt=&quot;COMPRESS=DEFLATE,BIGTIFF=YES&quot;)
r.out.gdal input=elevation_shade_byte createopt=&quot;COMPRESS=DEFLATE&quot; \
           output=elevation_shade.tif
# add overview images in GeoTIFF file for faster zooming
gdaladdo --config GDAL_CACHEMAX 2000 elevation_shade.tif 2 4 8 16
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.shade,</i> <i>d.his,</i> <i>g.region,</i> <i>r.shade,</i> <i>r.blend,</i> <i>r.colors,</i> <i>r.mapcalc,</i> <i>r.resamp.interp</i> <i></i></p> <h2>AUTHORS</h2>
<p>Jim Westervelt, U.S. Army Construction Engineering Research Laboratory <br/> Markus Metz: Enhanced fast C version of r.relief for GRASS GIS 7</p> <h2>SOURCE CODE</h2>
<p>Available at: r.relief source code (history)</p>
<p>Latest change: Thursday May 22 18:02:27 2025 in commit: 4003b4add3c8fdd4b5f41fc7c2b329aeaaa7653d</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
