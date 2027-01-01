---
title: "r3.out.vtk(1)"
name: "r3-out-vtk"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-out-vtk/"
description: "r3.out.vtk – Converts 3D raster maps into the VTK-ASCII format."
---

<p><i></i><b>r3.out.vtk</b> - Converts 3D raster maps into the VTK-ASCII format.</p> <h2>KEYWORDS</h2>
<p>raster3d, export, output, voxel, VTK</p> <h2>SYNOPSIS</h2>
<p>r3.out.vtk r3.out.vtk --help r3.out.vtk [-psmocl] [input=name[,name,...]] [output=name] [null=float] [top=string] [bottom=string] [rgbmaps=name[,name,...]] [vectormaps=name[,name,...]] [zscale=float] [precision=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Create VTK pointdata instead of VTK celldata (celldata is default)</dd> 
<dt><b>-s</b></dt> 
<dd>Create 3D elevation output with a top and a bottom surface, both raster maps are required.</dd> 
<dt><b>-m</b></dt> 
<dd>Use 3D raster mask (if exists) with input maps</dd> 
<dt><b>-o</b></dt> 
<dd>Scale factor affects the origin</dd> 
<dt><b>-c</b></dt> 
<dd>Correct the coordinates to match the VTK-OpenGL precision</dd> 
<dt><b>-l</b></dt> 
<dd>Do not convert the top-bottom resolution in case of lat long projection to meters</dd> 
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
<dd>3D raster map(s) to be converted to VTK-ASCII data format</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for VTK-ASCII output file</dd> 
<dt><b>null</b>=<i>float</i></dt> 
<dd>Float value to represent no data cell/points <br/> Default: <i>-99999.99</i></dd> 
<dt><b>top</b>=<i>string</i></dt> 
<dd>Top surface 2D raster map</dd> 
<dt><b>bottom</b>=<i>string</i></dt> 
<dd>Bottom surface 2D raster map</dd> 
<dt><b>rgbmaps</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Three (R,G,B) 3D raster maps to create RGB values [redmap,greenmap,bluemap]</dd> 
<dt><b>vectormaps</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Three (x,y,z) 3D raster maps to create vector values [xmap,ymap,zmap]</dd> 
<dt><b>zscale</b>=<i>float</i></dt> 
<dd>Scale factor for elevation <br/> Default: <i>1.0</i></dd> 
<dt><b>precision</b>=<i>integer</i></dt> 
<dd>Number of significant digits (floating point only) <br/> Options: <i>0-20</i> <br/> Default: <i>12</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The module <i>r3.out.vtk</i> outputs 3D raster maps into VTK-ASCII format. Maps are valid 3D raster maps in the current mapset search path. The <i>output</i> parameter is the name of a VTK-ASCII file which will be written in the current working directory. If <i>output</i> is not specified then standard output (stdout) is used. The module is sensitive to region settings (set with <i>g.region</i>).</p> <h2>NOTES</h2>
<p>This module generates <i>structured points</i> with <i>celldata</i> (default) or <i>pointdata</i>. If top and bottom surfaces are requested an <i>unstructured grid</i> with <i>celldata</i> or a <i>structured grid</i> with <i>pointdata</i> is generated. This data is put in a simple VTK-ASCII file. Neither XML nor binary output are supported. It is possible to choose more then one 3D raster map to be written in the VTK-ASCII file. Each <i>celldata</i> is named as the 3D raster map it represents. The user can visualize this file with the <i>VTK Toolkit</i>, <i>ParaView</i> and <i>MayaVi</i> which are based on VTK. In case of 3D raster map with partially no data, the threshold filter in ParaView can be used to visualize the valid data. Just filter all data which is greater/lesser than the chosen null value in the VTK-ASCII file.</p>
<p>The top and bottom region values are expected in meters. If a Latitude-Longitude (LL) coordinates are used, the elevation value for each voxel will be converted into degrees.</p>
<p>The <i>input</i>, <i>rgbmaps</i> and <i>vectormaps</i> parameters are optional, so only the geometry can be exported.</p>
<p>If the user defines <i>top</i> and <i>bottom</i> and the 2D and 3D region values differ, the 2D resolution will be adjusted to the 3D resolution. The elevation maps are expected in meters. If Lat/Long coordinates are used, the elevation will automatically converted into degree. If the surface and bottom maps are in a different unit than meters, use the scale parameter to convert them into meters.</p>
<p>The RGB voxel data can be created from 2D raster maps (Landsat TM images) with <i>r.to.rast3</i>. The values of the RGB maps must be within 0 and 255. If not, the values are automatically set to 0 and warnings will be printed to stderr.</p>
<p>The vector data is created from three 3D raster maps. Each map represents a vector component. So x, y and z components are required in this order. This data can be visualized with Glyph3d or StreamTracer filters within Paraview.</p>
<p>If the <i>-c</i> flag is used and the data should be visualised together with other data exported via <i>*.out.vtk</i> modules, be sure the <i>-c</i> flag was also set in these modules. But this will only work with data from the SAME location (the reference point for the coordinates transformation is based on the center point of the default region).</p> <h3>Difference between point- and celldata</h3>
<p><i>r3.out.vtk</i> can export 3D raster maps with different representations.</p> <ul> <li><i>pointdata</i> -- the cells/values are represented by the center of the cell. Instead of cells, points are created. Each point can hold different values, but the user can only visualize one value at a time.</li> <li><i>celldata</i> The cells are created with the same height, width and depth as in GRASS. Each cell can hold different values, but the user can only visualize one value at a time.</li>
</ul> <h2>EXAMPLES</h2> <h3>Simple Spearfish example</h3>
<pre>g.region -d
g.region res=150 res3=150 t=80 b=0 tbres=10
r.mapcalc &quot;bottom = 1800. - elevation.10m&quot;
# synthetic data, could be geological structures:
r3.mapcalc &quot;map3d = row()+col()+depth()&quot;
#export of volume to VTK:
r3.out.vtk -s input=map3d top=elevation.10m bottom=bottom output=/tmp/out.vtk
# visualize in paraview or other VTK viewer:
paraview --data=/tmp/out.vtk
</pre> <h3>Spearfish example with RGB data</h3>
<pre>#set the region
g.region -d
g.region n=4926970 s=4914857 w=591583 e=607793 res=50 res3=50 t=80 b=0 tbres=10
#create a bottom surface
r.mapcalc &quot;bottom = 1800. - elevation.10m&quot;
# synthetic data, could be geological structures:
r3.mapcalc &quot;map3d = row()+col()+depth()&quot;
#get some satellite images with r.in.onearth
r.in.onearth -l output=Sat tmband=Red
r.in.onearth -l output=Sat tmband=IR1
r.in.onearth -l output=Sat tmband=IR2
#Convert the 2D maps to 3D raster maps with r.to.rast3
r.to.rast3 input=SatLandsatTM_Red output=SatLandsatTM_Red
r.to.rast3 input=SatLandsatTM_IR1 output=SatLandsatTM_IR1
r.to.rast3 input=SatLandsatTM_IR2 output=SatLandsatTM_IR2
#export of volume to VTK:
r3.out.vtk -s rgbmaps=SatLandsatTM_IR1,SatLandsatTM_IR2,SatLandsatTM_Red
input=map3d top=elevation.10m bottom=bottom output=/tmp/out.vtk
# visualize in paraview or other VTK viewer:
paraview --data=/tmp/out.vtk
</pre> <h3>Spearfish example with vector data</h3>
<pre># set the region
g.region -d
g.region n=4926970 s=4914857 w=591583 e=607793 res=50 res3=50 t=80 b=0 tbres=10
# create a bottom surface
r.mapcalc &quot;bottom = 1800. - elevation.10m&quot;
# synthetic data, could be geological structures:
r3.mapcalc &quot;map3d = row()+col()+depth()&quot;
# synthetic vector data, could be groundwater stream vectors
r3.mapcalc &quot;x_part = sin(row())&quot;
r3.mapcalc &quot;y_part = cos(col())&quot;
r3.mapcalc &quot;z_part = sin(depth())&quot;
# export the stuff data to VTK:
r3.out.vtk -s vectormaps=x_part,y_part,z_part input=map3d top=elevation.10m
bottom=bottom output=/tmp/out.vtk
# visualize in paraview or other VTK viewer:
paraview --data=/tmp/out.vtk
# Now use the Glyph and Stream-Trace Filter to get nice vectors and streamlines
</pre> <h3>Slovakia3d example</h3>
<pre>#reduce resolution:
g.region -dp3 res=1000 res3=1000
r.mapcalc &quot;bottom = 100&quot;
#export of volume to VTK:
r3.out.vtk -s in=precip3d.500z50 top=dem500 bottom=bottom \
   output=/path/to/slovakia3d.vtk
# visualize in paraview or other VTK viewer:
paraview --data=/path/to/slovakia3d.vtk
# set Display style to ’surface#
# set Actor Control z to 10
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.out.vtk,</i> <i>r3.out.ascii,</i> <i>g.region</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.out.vtk source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
