---
title: "m.nviz.image(1)"
name: "m-nviz-image"
section: "1"
letter: "m"
url: "/docs/linux/man/1-m-nviz-image/"
description: "m.nviz.image – Creates a 3D rendering of GIS data. Renders surfaces (raster data), 2D/3D vector data, and volumes (3D raster data) in 3D."
---

<p><i></i><b>m.nviz.image</b> - Creates a 3D rendering of GIS data. <br/> Renders surfaces (raster data), 2D/3D vector data, and volumes (3D raster data) in 3D.</p> <h2>KEYWORDS</h2>
<p>miscellaneous, visualization, graphics, raster, vector, raster3d</p> <h2>SYNOPSIS</h2>
<p>m.nviz.image m.nviz.image --help m.nviz.image [-anb] [elevation_map=name[,name,...]] [elevation_value=value[,value,...]] [color_map=name[,name,...]] [color=name[,name,...]] [mask_map=name[,name,...]] [transparency_map=name[,name,...]] [transparency_value=value[,value,...]] [shininess_map=name[,name,...]] [shininess_value=value[,value,...]] [emission_map=name[,name,...]] [emission_value=value[,value,...]] [mode=string[,string,...]] [resolution_fine=value[,value,...]] [resolution_coarse=value[,value,...]] [style=string[,string,...]] [shading=string[,string,...]] [wire_color=name[,name,...]] [surface_position=x,y,z[,x,y,z,...]] [vline=name[,name,...]] [vline_layer=string[,string,...]] [vline_width=value[,value,...]] [vline_width_column=name[,name,...]] [vline_color=name[,name,...]] [vline_color_column=name[,name,...]] [vline_mode=string[,string,...]] [vline_height=value[,value,...]] [vline_position=x,y,z[,x,y,z,...]] [vpoint=name[,name,...]] [vpoint_layer=string[,string,...]] [vpoint_size=value[,value,...]] [vpoint_size_column=name[,name,...]] [vpoint_width=value[,value,...]] [vpoint_width_column=name[,name,...]] [vpoint_color=name[,name,...]] [vpoint_color_column=name[,name,...]] [vpoint_marker=string[,string,...]] [vpoint_marker_column=name[,name,...]] [vpoint_mode=string[,string,...]] [vpoint_position=x,y,z[,x,y,z,...]] [volume=name[,name,...]] [volume_mode=string[,string,...]] [volume_shading=string[,string,...]] [volume_position=x,y,z[,x,y,z,...]] [volume_resolution=value[,value,...]] [isosurf_level=volume:value[,volume:value,...]] [isosurf_color_map=name[,name,...]] [isosurf_color_value=name[,name,...]] [isosurf_transparency_map=name[,name,...]] [isosurf_transparency_value=value[,value,...]] [isosurf_shininess_map=name[,name,...]] [isosurf_shininess_value=value[,value,...]] [slice=volume:axis[,volume:axis,...]] [slice_position=x1,x2,y1,y2,z1,z2[,x1,x2,y1,y2,z1,z2,...]] [slice_transparency=value[,value,...]] [bgcolor=name] [position=x,y] [height=value] [perspective=value] [twist=value] [zexag=value] [focus=x,y,z] [light_position=x,y,z] [light_color=name] [light_brightness=integer] [light_ambient=integer] [fringe=string[,string,...]] [fringe_color=name] [fringe_elevation=integer] [cplane=value[,value,...]] [cplane_position=x,y,z[,x,y,z,...]] [cplane_rotation=value[,value,...]] [cplane_tilt=value[,value,...]] [cplane_shading=string] [arrow_position=x,y] [arrow_size=value] [arrow_color=name] output=name format=string size=width,height [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Use draw mode for all loaded surfaces</dd> 
<dt><b>-n</b></dt> 
<dd>Toggles normal direction of all isosurfaces (changes light effect)</dd> 
<dt><b>-b</b></dt> 
<dd>Draw volume box</dd> 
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
<dt><b>elevation_map</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of raster map(s) for elevation</dd> 
<dt><b>elevation_value</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Constant elevation value(s) to use instead of a raster DEM</dd> 
<dt><b>color_map</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of raster map(s) for color</dd> 
<dt><b>color</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Color value(s) <br/> Either a standard color name or R:G:B triplet</dd> 
<dt><b>mask_map</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of raster map(s) for mask</dd> 
<dt><b>transparency_map</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of raster map(s) for transparency</dd> 
<dt><b>transparency_value</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Transparency value(s) <br/> Options: <i>0-255</i></dd> 
<dt><b>shininess_map</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of raster map(s) for shininess</dd> 
<dt><b>shininess_value</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Shininess value(s) <br/> Options: <i>0-255</i></dd> 
<dt><b>emission_map</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of raster map(s) for emission</dd> 
<dt><b>emission_value</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Emission value(s) <br/> Options: <i>0-255</i></dd> 
<dt><b>mode</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Draw mode <br/> Options: <i>coarse, fine, both</i> <br/> Default: <i>fine</i></dd> 
<dt><b>resolution_fine</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Fine resolution <br/> Default: <i>6</i></dd> 
<dt><b>resolution_coarse</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Coarse resolution <br/> Default: <i>9</i></dd> 
<dt><b>style</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Draw style <br/> Options: <i>wire, surface</i> <br/> Default: <i>surface</i></dd> 
<dt><b>shading</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Shading <br/> Options: <i>flat, gouraud</i> <br/> Default: <i>gouraud</i></dd> 
<dt><b>wire_color</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Wire color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>136:136:136</i></dd> 
<dt><b>surface_position</b>=<i>x,y,z[,</i><i>x,y,z</i>,...]</dt> 
<dd>Surface position <br/> Default: <i>0,0,0</i></dd> 
<dt><b>vline</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of vector map <br/> Name of line vector overlay map(s)</dd> 
<dt><b>vline_layer</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Layer number or name <br/> Layer number or name for thematic mapping <br/> Default: <i>1</i></dd> 
<dt><b>vline_width</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Vector line width <br/> Options: <i>1-100</i> <br/> Default: <i>2</i></dd> 
<dt><b>vline_width_column</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of width definition column <br/> Name of attribute column</dd> 
<dt><b>vline_color</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Vector line color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>blue</i></dd> 
<dt><b>vline_color_column</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of color definition column <br/> Name of attribute column</dd> 
<dt><b>vline_mode</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Vector line display mode <br/> Options: <i>surface, flat</i> <br/> Default: <i>surface</i> <br/> <b>surface</b>: drape on raster surface <br/> <b>flat</b>: draw at constant elevation</dd> 
<dt><b>vline_height</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Vector line height <br/> Options: <i>0-1000</i> <br/> Default: <i>0</i></dd> 
<dt><b>vline_position</b>=<i>x,y,z[,</i><i>x,y,z</i>,...]</dt> 
<dd>Vector lines position <br/> Default: <i>0,0,0</i></dd> 
<dt><b>vpoint</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of vector map <br/> Name of point vector overlay map(s)</dd> 
<dt><b>vpoint_layer</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Layer number or name <br/> Layer number or name for thematic mapping <br/> Default: <i>1</i></dd> 
<dt><b>vpoint_size</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Icon size (map units) <br/> Options: <i>0-1000</i> <br/> Default: <i>100</i></dd> 
<dt><b>vpoint_size_column</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of size definition column <br/> Name of attribute column</dd> 
<dt><b>vpoint_width</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Icon width <br/> Options: <i>1-1000</i> <br/> Default: <i>2</i></dd> 
<dt><b>vpoint_width_column</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of width definition column <br/> Name of attribute column</dd> 
<dt><b>vpoint_color</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Icon color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>blue</i></dd> 
<dt><b>vpoint_color_column</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of color definition column <br/> Name of attribute column</dd> 
<dt><b>vpoint_marker</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Icon marker <br/> Options: <i>x, box, sphere, cube, diamond, dec_tree, con_tree, aster, gyro, histogram</i> <br/> Default: <i>sphere</i></dd> 
<dt><b>vpoint_marker_column</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of marker definition column <br/> Name of attribute column</dd> 
<dt><b>vpoint_mode</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>3D vector point display mode <br/> Options: <i>surface, 3D</i> <br/> Default: <i>3D</i> <br/> <b>surface</b>: drape on raster surface <br/> <b>3D</b>: place at 3D point’s z-elevation</dd> 
<dt><b>vpoint_position</b>=<i>x,y,z[,</i><i>x,y,z</i>,...]</dt> 
<dd>Vector points position <br/> Default: <i>0,0,0</i></dd> 
<dt><b>volume</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of 3D raster map(s)</dd> 
<dt><b>volume_mode</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Volume draw mode <br/> Options: <i>isosurface, slice</i> <br/> Default: <i>isosurface</i></dd> 
<dt><b>volume_shading</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Volume shading <br/> Options: <i>flat, gouraud</i> <br/> Default: <i>gouraud</i></dd> 
<dt><b>volume_position</b>=<i>x,y,z[,</i><i>x,y,z</i>,...]</dt> 
<dd>Volume position <br/> Default: <i>0,0,0</i></dd> 
<dt><b>volume_resolution</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Volume resolution <br/> Default: <i>3</i></dd> 
<dt><b>isosurf_level</b>=<i>volume:value[,</i><i>volume:value</i>,...]</dt> 
<dd>Isosurface level</dd> 
<dt><b>isosurf_color_map</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of volume for isosurface color</dd> 
<dt><b>isosurf_color_value</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Isosurface color <br/> Either a standard color name or R:G:B triplet</dd> 
<dt><b>isosurf_transparency_map</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of 3D raster map(s) for isosurface transparency</dd> 
<dt><b>isosurf_transparency_value</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Transparency value(s)for isosurfaces <br/> Options: <i>0-255</i></dd> 
<dt><b>isosurf_shininess_map</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of 3D raster map(s) for shininess</dd> 
<dt><b>isosurf_shininess_value</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Shininess value(s) for isosurfaces <br/> Options: <i>0-255</i></dd> 
<dt><b>slice</b>=<i>volume:axis[,</i><i>volume:axis</i>,...]</dt> 
<dd>Volume slice parallel to given axis (x, y, z)</dd> 
<dt><b>slice_position</b>=<i>x1,x2,y1,y2,z1,z2[,</i><i>x1,x2,y1,y2,z1,z2</i>,...]</dt> 
<dd>Volume slice position <br/> Default: <i>0,1,0,1,0,1</i></dd> 
<dt><b>slice_transparency</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Volume slice transparency <br/> Options: <i>0-255</i> <br/> Default: <i>0</i></dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Background color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>white</i></dd> 
<dt><b>position</b>=<i>x,y</i></dt> 
<dd>Viewpoint position (x,y model coordinates) <br/> Options: <i>0.0-1.0</i> <br/> Default: <i>0.84,0.16</i></dd> 
<dt><b>height</b>=<i>value</i></dt> 
<dd>Viewpoint height (in map units)</dd> 
<dt><b>perspective</b>=<i>value</i></dt> 
<dd>Viewpoint field of view (in degrees) <br/> Options: <i>1-180</i> <br/> Default: <i>40</i></dd> 
<dt><b>twist</b>=<i>value</i></dt> 
<dd>Viewpoint twist angle (in degrees) <br/> Options: <i>-180-180</i> <br/> Default: <i>0</i></dd> 
<dt><b>zexag</b>=<i>value</i></dt> 
<dd>Vertical exaggeration</dd> 
<dt><b>focus</b>=<i>x,y,z</i></dt> 
<dd>Focus to point on surface (from SW corner in map units)</dd> 
<dt><b>light_position</b>=<i>x,y,z</i></dt> 
<dd>Light position (x,y,z model coordinates) <br/> Default: <i>0.68,-0.68,0.80</i></dd> 
<dt><b>light_color</b>=<i>name</i></dt> 
<dd>Light color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>white</i></dd> 
<dt><b>light_brightness</b>=<i>integer</i></dt> 
<dd>Light brightness <br/> Options: <i>0-100</i> <br/> Default: <i>80</i></dd> 
<dt><b>light_ambient</b>=<i>integer</i></dt> 
<dd>Light ambient <br/> Options: <i>0-100</i> <br/> Default: <i>20</i></dd> 
<dt><b>fringe</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Fringe edges <br/> Options: <i>nw, ne, sw, se</i> <br/> <b>nw</b>: North-West edge <br/> <b>ne</b>: North-East edge <br/> <b>sw</b>: South-West edge <br/> <b>se</b>: South-East edge</dd> 
<dt><b>fringe_color</b>=<i>name</i></dt> 
<dd>Fringe color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>grey</i></dd> 
<dt><b>fringe_elevation</b>=<i>integer</i></dt> 
<dd>Fringe elevation <br/> Default: <i>55</i></dd> 
<dt><b>cplane</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Cutting plane index (0-5)</dd> 
<dt><b>cplane_position</b>=<i>x,y,z[,</i><i>x,y,z</i>,...]</dt> 
<dd>Cutting plane x,y,z coordinates <br/> Default: <i>0,0,0</i></dd> 
<dt><b>cplane_rotation</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Cutting plane rotation along the vertical axis <br/> Options: <i>0-360</i> <br/> Default: <i>0</i></dd> 
<dt><b>cplane_tilt</b>=<i>value[,</i><i>value</i>,...]</dt> 
<dd>Cutting plane tilt <br/> Options: <i>0-360</i> <br/> Default: <i>0</i></dd> 
<dt><b>cplane_shading</b>=<i>string</i></dt> 
<dd>Cutting plane color (between two surfaces) <br/> Options: <i>clear, top, bottom, blend, shaded</i> <br/> Default: <i>clear</i></dd> 
<dt><b>arrow_position</b>=<i>x,y</i></dt> 
<dd>Place north arrow at given position    (in screen coordinates from bottom left corner)</dd> 
<dt><b>arrow_size</b>=<i>value</i></dt> 
<dd>North arrow size (in map units)</dd> 
<dt><b>arrow_color</b>=<i>name</i></dt> 
<dd>North arrow color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>black</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output image file (without extension)</dd> 
<dt><b>format</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Graphics file format <br/> Options: <i>ppm, tif</i> <br/> Default: <i>ppm</i></dd> 
<dt><b>size</b>=<i>width,height</i> <b>[required]</b></dt> 
<dd>Size (width, height) of output image <br/> Default: <i>640,480</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>m.nviz.image</i> allows users to realistically render multiple <i>surfaces</i> (raster data) in a 3D space, optionally using thematic coloring, draping 2D <i>vector</i> data over the surfaces, displaying 3D vector data in the space, and visualization of <i>volume</i> data (3D raster data) from the command line.</p> <h2>EXAMPLE</h2>
<p>Render elevation map in a 3D space. <br/>
</p>
<pre>g.region raster=elevation
m.nviz.image elevation_map=elevation output=elev perspective=15
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI 3D viewer</i> <i></i></p> <h2>AUTHORS</h2>
<p>Martin Landa, Google Summer of Code 2008 (mentor: Michael Barton) and Google Summer of Code 2010 (mentor: Helena Mitasova) <br/> Anna Kratochvilova, Google Summer of Code 2011 (mentor: Martin Landa)</p> <h2>SOURCE CODE</h2>
<p>Available at: m.nviz.image source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Miscellaneous index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
