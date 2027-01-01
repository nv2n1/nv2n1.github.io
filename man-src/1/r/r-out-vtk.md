---
title: "r.out.vtk(1)"
name: "r-out-vtk"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-out-vtk/"
description: "r.out.vtk – Converts raster maps into the VTK-ASCII format."
---

<p><i></i><b>r.out.vtk</b> - Converts raster maps into the VTK-ASCII format.</p> <h2>KEYWORDS</h2>
<p>raster, export, output, VTK</p> <h2>SYNOPSIS</h2>
<p>r.out.vtk r.out.vtk --help r.out.vtk [-pstvoc] [input=name[,name,...]] [output=name] [elevation=name] [null=float] [z=float] [rgbmaps=string[,string,...]] [vectormaps=string[,string,...]] [zscale=float] [precision=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Create VTK point data instead of VTK cell data (if no elevation map is given)</dd> 
<dt><b>-s</b></dt> 
<dd>Use structured grid for elevation (not recommended)</dd> 
<dt><b>-t</b></dt> 
<dd>Use polydata-trianglestrips for elevation grid creation</dd> 
<dt><b>-v</b></dt> 
<dd>Use polydata-vertices for elevation grid creation (to use with vtkDelauny2D)</dd> 
<dt><b>-o</b></dt> 
<dd>Scale factor affects the origin (if no elevation map is given)</dd> 
<dt><b>-c</b></dt> 
<dd>Correct the coordinates to match the VTK-OpenGL precision</dd> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Raster map(s) to be converted to VTK-ASCII data format</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for VTK-ASCII output file</dd> 
<dt><b>elevation</b>=<i>name</i></dt> 
<dd>Name of input elevation raster map</dd> 
<dt><b>null</b>=<i>float</i></dt> 
<dd>Value to represent no data cell <br/> Default: <i>-99999.99</i></dd> 
<dt><b>z</b>=<i>float</i></dt> 
<dd>Constant elevation (if no elevation map is specified) <br/> Default: <i>0.0</i></dd> 
<dt><b>rgbmaps</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Three (r,g,b) raster maps to create RGB values [redmap,greenmap,bluemap]</dd> 
<dt><b>vectormaps</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Three (x,y,z) raster maps to create vector values [xmap,ymap,zmap]</dd> 
<dt><b>zscale</b>=<i>float</i></dt> 
<dd>Scale factor for elevation <br/> Default: <i>1.0</i></dd> 
<dt><b>precision</b>=<i>integer</i></dt> 
<dd>Number of significant digits (floating point only) <br/> Options: <i>0-20</i> <br/> Default: <i>12</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>Outputs <i>raster</i> maps in <i>VTK-ASCII</i> format. <i>Map’s</i> are valid raster map’s in the current mapset. <i>output</i> is the name of an VTK-ASCII file which will be written in the current working directory. If <i>output</i> is not specified then <b>stdout</b> is used. The module is sensitive to region settings (set with g.region).</p>
<p>Elevation, scaling, point/celldata, vector and RGB Data are supported. If the map is in LL projection, the elevation values will automatically scaled to degrees. It is supposed that the elevation values are provided in meters. If the elevation values are in a different unit than meters, use the scale parameter to convert the units.</p>
<p>If no elevation map is given, the user can set the height of the map by one value. Point or cell data are available. Also scaling is supported for this elevation value. The elevation value must be provided in meters.</p>
<p>The RGB input requires three raster maps: red, green, blue - in this order. The maps must have values between 0 and 255, otherwise you will get lots of warnings and the values are set to 0. More than one RGB dataset (3 maps) is not supported.</p>
<p>The vector input requires three raster maps: x, y, z -- defining the vector coordinates - in this order. More than one vector dataset (3 maps) is not supported.</p> <h2>NOTES</h2>
<p>This filter generates:</p> <ul> <li><i>structured points</i> with <i>celldata</i> or <i>pointdata</i> if no elevationfile is given</li> <li><i>structured grid</i> (not recommendet) with <i>pointdata</i> if an elevationfile is given</li> <li><i>polydataset</i> with <i>pointdata</i> if an elevationfile is given (default)</li>
</ul><p>and puts this in a simple VTK-ASCII file. Nor XML or binary output are supported. It is possible to choose more then one raster map to be written to the VTK-ASCII file. Each cell-/pointdata is named like the raster map it represents. You can visualize this file with the <i>VTK Toolkit</i>, <i>Paraview</i> and <i>MayaVi</i> which are based on VTK. If you have a raster map with partly no data, use the threshold filter in paraview to visualize the valid data. Just filter all data which is greater/lesser than the chosen null value in the VTK-ASCII file.
<br/>
If elevation map is chosen, a polygonal grid is created with <i>quads</i>, but the user can choose also <i>triangle strips</i> or <i>vertices</i>. These dataformats a documented at <i>VTK Toolkit</i>.</p><p>If the &quot;-c&quot; flag is used and the data should be visualised together with other data exported via *.out.vtk modules, be sure the &quot;-c&quot; flag was also set in these modules. But this will only work with data from the SAME location (The reference point for the coordinates transformation is based on the center point of the default region).</p> <h3>Difference between point- and celldata</h3>
<p>r.out.vtk can export raster cells with different representations.</p> <ul> <li><i>pointdata</i> -- the cells/values are represented by the center of the cell. Instead of cells, points are created. Each point can hold different values, but the user can only visualize one value at a time. These points can be connected in different ways.</li> <li><i>celldata</i> -- is only provided if no elevation map is given. The cells are created with the same height and width as in GRASS. Each cell can hold different values, but the user can only visualize one value at a time.</li>
</ul> <h2>EXAMPLE</h2> <h3>Simple Spearfish example</h3>
<pre># set region
g.region n=4926970 s=4914857 w=591583 e=607793 res=50 -p
# export the data
r.out.vtk input=elevation.10m,slope,aspect elevation=elevation.10m output=/tmp/out.vtk
# visualize in Paraview or other VTK viewer:
paraview --data=/tmp/out.vtk
</pre> <h3>Spearfish example with RGB data</h3>
<pre>#set the region
g.region n=4926990 s=4914840 w=591570 e=607800 res=30 -p
# using r.in.wms to create RGB data to get a satellite coverage
r.in.wms layers=global_mosaic mapserver=http://wms.jpl.nasa.gov/wms.cgi \
         output=wms_global_mosaic
# export the data to VTK
r.out.vtk rgbmaps=wms_global_mosaic.red,wms_global_mosaic.green,wms_global_mosaic.blue \
          elevation=elevation.10m output=/tmp/out.vtk
# visualize in Paraview or other VTK viewer:
paraview --data=/tmp/out.vtk
</pre>
<p><b>Paraview RGB visualization notes</b></p>
<p>To achieve proper RGB overlay:</p> <ul> <li>In Paraview, click &quot;Apply&quot;</li> <li>Select the &quot;Display&quot; tab and choose &quot;Color by&quot; to switch from input scalars to rgb scalars</li> <li>Disable the &quot;Map Scalars&quot; check button in the display tab to avoid the use of a lookup table</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r3.out.vtk,</i> <i>r.out.ascii,</i> <i>g.region</i> <i></i> <br/> GRASS and Paraview Wiki page</p> <h2>AUTHOR</h2>
<p>Soeren Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r.out.vtk source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
