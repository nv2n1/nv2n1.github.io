---
title: "r.to.rast3elev(1)"
name: "r-to-rast3elev"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-to-rast3elev/"
description: "r.to.rast3elev – Creates a 3D volume map based on 2D elevation and value raster maps."
---

<p><i></i><b>r.to.rast3elev</b> - Creates a 3D volume map based on 2D elevation and value raster maps.</p> <h2>KEYWORDS</h2>
<p>raster, conversion, raster3d, voxel</p> <h2>SYNOPSIS</h2>
<p>r.to.rast3elev r.to.rast3elev --help r.to.rast3elev [-ulm] input=name[,name,...] elevation=name[,name,...] output=name [upper=float] [lower=float] [tilesize=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-u</b></dt> 
<dd>Use the input map values to fill the upper cells</dd> 
<dt><b>-l</b></dt> 
<dd>Use the input map values to fill the lower cells</dd> 
<dt><b>-m</b></dt> 
<dd>Use 3D raster mask (if exists) with input map</dd> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input raster map(s)</dd> 
<dt><b>elevation</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input elevation raster map(s)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output 3D raster map</dd> 
<dt><b>upper</b>=<i>float</i></dt> 
<dd>The value to fill the upper cells, default is null</dd> 
<dt><b>lower</b>=<i>float</i></dt> 
<dd>The value to fill the lower cells, default is null</dd> 
<dt><b>tilesize</b>=<i>integer</i></dt> 
<dd>The maximum tile size in kilo bytes. Default is 32KB. <br/> Default: <i>32</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.to.rast3elev</i> creates a 3D volume map based on 2D elevation and value raster maps. If the 2d and 3d region settings are different, the 2d resolution will be adjust to the 3d resolution. <br/>
</p>
<table> <tr> <td><i>How r.to.rast3elev works</i></td> </tr>
</table> <h2>NOTES</h2>
<p>The height of the 2D elevation maps will be used to verify the position within the 3D region. If the cell value of the elevation raster maps is located within the 3D region, the cell value of the appropriate 2D input raster maps will be written to the associated 3D cell. There are flags and options to fill the upper and lower 3D cells with a specific value, or the input raster maps values.</p> <h2>EXAMPLES</h2>
<p>Simple Spearfish sample data set example <br/>
</p>
<pre>g.region raster=elevation.10m -p
g.region res=200 res3=200 t=2000 b=0 tbres=20 -p
# Write the values of raster map soils based on the elevation of elevation.10m
# to the 3D map volev
r.to.rast3elev in=soils elev=elevation.10m out=volev
# Write the values of map soils based on the elevation of elevation.10m
# to the 3D map volev_l and fill the lower cells with the soils map values
r.to.rast3elev in=soils elev=elevation.10m out=volev_l -l
# Write the values of map soils based on the elevation of elevation.10m
# to the 3D map volev_u and fill the upper cells with the soils map values
r.to.rast3elev in=soils elev=elevation.10m out=volev_u -u
# Example with multiple elevation maps.
## first we need three support maps
r.mapcalc expression=&quot;one = 1&quot;
r.mapcalc expression=&quot;two = 2&quot;
r.mapcalc expression=&quot;three = 3&quot;
## Now we generate the new evelation maps
r.mapcalc expression=&quot;elev_mid = elevation.10m - 500&quot;
r.mapcalc expression=&quot;elev_bottom = elevation.10m - 1000&quot;
## Now fill the lower cells below the elevation maps with the values one, two and three
r.to.rast3elev -l input=one,two,three elevation=elevation.10m,elev_mid,elev_bottom output=threelayer
## Export the map for visualization with paraview (https://www.paraview.org)
## By default the null value is -9999.99, we adjust it to 0.0 for
## better visualization
r3.out.vtk null=0.0 input=threelayer output=/tmp/threelayer.vtk
# Start paraview
paraview --data=/tmp/threelayer.vtk
# Note: First you need to choose the surface representation style and
# then color by &quot;threelayer&quot; in paraview.
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.to.rast3,</i> <i>r3.cross.rast,</i> <i>g.region</i> <i></i></p> <h2>AUTHOR</h2>
<p>Soeren Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r.to.rast3elev source code (history)</p>
<p>Latest change: Tuesday Feb 18 17:20:26 2025 in commit: 688e625e7db3be9a465ce99ba25f36d2ebdd5aeb</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
