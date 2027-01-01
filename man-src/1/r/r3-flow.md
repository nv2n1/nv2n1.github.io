---
title: "r3.flow(1)"
name: "r3-flow"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-flow/"
description: "r3.flow – Computes 3D flow lines and 3D flow accumulation."
---

<p><i></i><b>r3.flow</b> - Computes 3D flow lines and 3D flow accumulation.</p> <h2>KEYWORDS</h2>
<p>raster3d, hydrology, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.flow r3.flow --help r3.flow [-a] [input=name] [vector_field=name[,name,...]] [seed_points=name] [flowline=name] [flowaccumulation=name] [sampled=name] [unit=string] [step=float] [limit=integer] [max_error=float] [skip=integer[,integer,...]] [direction=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Create and fill attribute table</dd> 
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
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of input 3D raster map</dd> 
<dt><b>vector_field</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Names of three 3D raster maps describing x, y, z components of vector field</dd> 
<dt><b>seed_points</b>=<i>name</i></dt> 
<dd>Name of vector map with points from which flow lines are generated <br/> If no map is provided, flow lines are generated from each cell of the input 3D raster</dd> 
<dt><b>flowline</b>=<i>name</i></dt> 
<dd>Name for vector map of flow lines</dd> 
<dt><b>flowaccumulation</b>=<i>name</i></dt> 
<dd>Name for output flowaccumulation 3D raster</dd> 
<dt><b>sampled</b>=<i>name</i></dt> 
<dd>Name for 3D raster sampled by flowlines <br/> Values of this 3D raster will be stored as attributes of flowlines segments</dd> 
<dt><b>unit</b>=<i>string</i></dt> 
<dd>Unit of integration step <br/> Default unit is cell <br/> Options: <i>time, length, cell</i> <br/> Default: <i>cell</i> <br/> <b>time</b>: elapsed time <br/> <b>length</b>: length in map units <br/> <b>cell</b>: length in cells (voxels)</dd> 
<dt><b>step</b>=<i>float</i></dt> 
<dd>Integration step in selected unit <br/> Default step is 0.25 cell <br/> Default: <i>0.25</i></dd> 
<dt><b>limit</b>=<i>integer</i></dt> 
<dd>Maximum number of steps <br/> Default: <i>2000</i></dd> 
<dt><b>max_error</b>=<i>float</i></dt> 
<dd>Maximum error of integration <br/> Influences step, increase maximum error to allow bigger steps <br/> Default: <i>1e-5</i></dd> 
<dt><b>skip</b>=<i>integer[,</i><i>integer</i>,...]</dt> 
<dd>Number of cells between flow lines in x, y and z direction</dd> 
<dt><b>direction</b>=<i>string</i></dt> 
<dd>Compute flowlines upstream, downstream or in both direction. <br/> Options: <i>up, down, both</i> <br/> Default: <i>down</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>Module <i>r3.flow</i> computes 3D flow lines and 3D flow accumulation. It accepts either three 3D raster maps representing the vector field or one 3D raster map. In case of one map, it computes on-the-fly gradient field.</p> <h3>Flow lines</h3>
<p>Flow lines are computed either from points (seeds) provided in <b>seed_points</b> vector map, or if there are no seeds, it creates seeds in a regular grid in the center of voxels (3D raster cells). Parameter <b>skip</b> then controls the step between the regularly distributed seeds. If skip is not provided, r3.flow decides optimal skip for each dimension based on current 3D region as one tenth of the number of columns, rows, and depths. Flow lines can be computed in upstream direction (in the direction of gradient or vector field), in downstream direction or in both directions.</p> <h3>Flow accumulation</h3>
<p>Flow accumulation is computed as the number of flow lines traversing each voxel. Since the flow lines are computed for each voxel, the flow accumulation computation can be more demanding. Parameter skip does not influence the flow accumulation computation, parameter direction does.</p> <h3>Flow line integration</h3>
<p>Flow line integration can be influenced by several parameters. Option <b>step</b> controls the integration step and influences the precision and computational time. The unit of step can be defined either in terms of the size of the voxel (3D raster cell), length in map units, or as elapsed time. Option <b>limit</b> specifies the maximum number of steps of each flow line.</p> <h3>Attributes</h3>
<p>Without using flag <b>a</b>, no attribute table is created and each flow line is represented by one vector line with one category. With <b>a</b> flag, an attribute table is created and each category (record) represents one segment of a flowline, so that attributes specific for segments can be written. In case of <b>vector_field</b> input, only velocity is written, in case of <b>input</b> option, also values of the input 3D raster are written. Option <b>sampled</b> allows sampling (query) given 3D raster by flow lines (computed from different 3D raster) and write the values of the given 3D raster as attributes of the flow line segments. Note that using <b>a</b> flag results in longer computation time, so consider increasing <b>step</b> and <b>max_error</b> parameter.</p> <h2>NOTES</h2>
<p>r3.flow uses Runge-Kutta with adaptive step size (Cash-Karp method).</p> <h2>EXAMPLES</h2>
<p>First we create input data using example 1 from r3.gwflow manual page: <br/>
</p>
<pre># set the region accordingly
g.region res=25 res3=25 t=100 b=0 n=1000 s=0 w=0 e=1000 -p3
# now create the input raster maps for a confined aquifer
r3.mapcalc expression=&quot;phead = if(row() == 1 &amp;&amp; depth() == 4, 50, 40)&quot;
r3.mapcalc expression=&quot;status = if(row() == 1 &amp;&amp; depth() == 4, 2, 1)&quot;
r3.mapcalc expression=&quot;well = if(row() == 20 &amp;&amp; col() == 20 &amp;&amp; depth() == 2, -0.25, 0)&quot;
r3.mapcalc expression=&quot;hydcond = 0.00025&quot;
r3.mapcalc expression=&quot;syield = 0.0001&quot;
r.mapcalc  expression=&quot;recharge = 0.0&quot;
r3.gwflow solver=cg phead=phead status=status hc_x=hydcond hc_y=hydcond  \
   hc_z=hydcond q=well s=syield r=recharge output=gwresult dt=8640000 vx=vx vy=vy vz=vz budget=budget
</pre>
<p>Then we compute flow lines in both directions and downstream flowaccumulation. <br/>
</p>
<pre>r3.flow vector_field=vx,vy,vz flowline=gw_flowlines skip=5,5,2 direction=both
r3.flow vector_field=vx,vy,vz flowaccumulation=gw_flowacc
</pre>
<p>We can visualize the result in 3D view:</p>
<p>We can store velocity values (and values of the input 3D raster map if we use option <b>input</b>) for each segment of flow line in an attribute table. <br/>
</p>
<pre>r3.flow -a vector_field=vx,vy,vz flowline=gw_flowlines skip=5,5,2 direction=both
v.colors map=flowlines_color@user1 use=attr column=velocity color=bcyr
</pre><p>Again, we visualize the result in 3D view and we check ’use color for thematic rendering’ on 3D view vector page.</p><h2>SEE ALSO</h2>
<p><i></i> <i>r.flow,</i> <i>r3.gradient,</i> <i>r3.gwflow</i> <i></i></p> <h2>AUTHOR</h2>
<p>Anna Petrasova, NCSU GeoForAll Lab, developed during GSoC 2014.</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.flow source code (history)</p>
<p>Latest change: Monday Nov 03 07:16:48 2025 in commit: c96796774942e46bbababcd652d3986d4e295665</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
