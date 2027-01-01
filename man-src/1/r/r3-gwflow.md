---
title: "r3.gwflow(1)"
name: "r3-gwflow"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-gwflow/"
description: "r3.gwflow – Numerical calculation program for transient, confined groundwater flow in three dimensions."
---

<p><i></i><b>r3.gwflow</b> - Numerical calculation program for transient, confined groundwater flow in three dimensions.</p> <h2>KEYWORDS</h2>
<p>raster3d, groundwater flow, voxel, hydrology</p> <h2>SYNOPSIS</h2>
<p>r3.gwflow r3.gwflow --help r3.gwflow [-mf] phead=name status=name hc_x=name hc_y=name hc_z=name [sink=name] yield=name [recharge=name] output=name [velocity_x=name] [velocity_y=name] [velocity_z=name] [budget=name] dtime=float [maxit=integer] [error=float] [solver=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>Use 3D raster mask (if exists)</dd> 
<dt><b>-f</b></dt> 
<dd>Use a full filled quadratic linear equation system, default is a sparse linear equation system.</dd> 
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
<dt><b>phead</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Input 3D raster map with initial piezometric heads in [m]</dd> 
<dt><b>status</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Input 3D raster map providing the status for each cell, = 0 - inactive, 1 - active, 2 - dirichlet</dd> 
<dt><b>hc_x</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Input 3D raster map with the x-part of the hydraulic conductivity tensor in [m/s]</dd> 
<dt><b>hc_y</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Input 3D raster map with the y-part of the hydraulic conductivity tensor in [m/s]</dd> 
<dt><b>hc_z</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Input 3D raster map with the z-part of the hydraulic conductivity tensor in [m/s]</dd> 
<dt><b>sink</b>=<i>name</i></dt> 
<dd>Input 3D raster map with sources and sinks in [m^3/s]</dd> 
<dt><b>yield</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Specific yield [1/m] input 3D raster map</dd> 
<dt><b>recharge</b>=<i>name</i></dt> 
<dd>Recharge input 3D raster map in m^3/s</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output 3D raster map storing the piezometric head result of the numerical calculation</dd> 
<dt><b>velocity_x</b>=<i>name</i></dt> 
<dd>Output 3D raster map storing the groundwater filter velocity vector part in x direction [m/s]</dd> 
<dt><b>velocity_y</b>=<i>name</i></dt> 
<dd>Output 3D raster map storing the groundwater filter velocity vector part in y direction [m/s]</dd> 
<dt><b>velocity_z</b>=<i>name</i></dt> 
<dd>Output 3D raster map storing the groundwater filter velocity vector part in z direction [m/s]</dd> 
<dt><b>budget</b>=<i>name</i></dt> 
<dd>Output 3D raster map storing the groundwater budget for each cell [m^3/s]</dd> 
<dt><b>dtime</b>=<i>float</i> <b>[required]</b></dt> 
<dd>The calculation time in seconds <br/> Default: <i>86400</i></dd> 
<dt><b>maxit</b>=<i>integer</i></dt> 
<dd>Maximum number of iteration used to solve the linear equation system <br/> Default: <i>10000</i></dd> 
<dt><b>error</b>=<i>float</i></dt> 
<dd>Error break criteria for iterative solver <br/> Default: <i>0.000001</i></dd> 
<dt><b>solver</b>=<i>name</i></dt> 
<dd>The type of solver which should solve the symmetric linear equation system <br/> Options: <i>cg, pcg, cholesky</i> <br/> Default: <i>cg</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>This numerical module calculates implicit transient and steady state, confined groundwater flow in three dimensions based on volume maps and the current 3D region settings. All initial- and boundary-conditions must be provided as volume maps. The unit of the current coordinate reference system must be meters.</p>
<p>This module is sensitive to mask settings. All cells which are outside the mask are ignored and handled as no flow boundaries.</p>
<p>The module calculates the piezometric head and optionally the water balance for each cell and the groundwater velocity field in 3 dimensions. The vector components can be visualized with ParaView if they are exported with <i>r3.out.vtk</i>.</p>
<p>The groundwater flow will always be calculated transient. For steady state computation the user should set the timestep to a large number (billions of seconds) or set the specific yield raster map to zero.</p> <h2>NOTES</h2>
<p>The groundwater flow calculation is based on Darcy’s law and a numerical implicit finite volume discretization. The discretization results in a symmetric and positive definite linear equation system in form of <i>Ax = b</i>, which must be solved. The groundwater flow partial differential equation is of the following form:</p>
<p>(dh/dt)*S = div (K grad h) + q</p>
<p>In detail for 3 dimensions:</p>
<p>(dh/dt)*S = Kxx * (d^2h/dx^2) + Kyy * (d^2h/dy^2) + Kzz * (d^2h/dz^2) + q</p> <ul> <li>h -- the piezometric head im meters [m]</li> <li>dt -- the time step for transient calculation in seconds [s]</li> <li>S -- the specific yield [1/m]</li> <li>b -- the bottom surface of the aquifer meters [m]</li> <li>Kxx -- the hydraulic conductivity tensor part in x direction in meter per second [m/s]</li> <li>Kyy -- the hydraulic conductivity tensor part in y direction in meter per seconds [m/s]</li> <li>Kzz -- the hydraulic conductivity tensor part in z direction in meter per seconds [m/s]</li> <li>q - inner source/sinc in [1/s]</li>
</ul> <p>Two different boundary conditions are implemented, the Dirichlet and Neumann conditions. By default the calculation area is surrounded by homogeneous Neumann boundary conditions. The calculation and boundary status of single cells can be set with the status map, the following cell states are supported:</p> <ul> <li>0 == inactive - the cell with status 0 will not be calculated, active cells will have a no flow boundary to an inactive cell</li> <li>1 == active - this cell is used for groundwater calculation, inner sources can be defined for those cells</li> <li>2 == Dirichlet - cells of this type will have a fixed piezometric head value which do not change over time</li>
</ul> <p>Note that all required raster maps are read into main memory. Additionally the linear equation system will be allocated, so the memory consumption of this module rapidely grow with the size of the input maps.</p>
<p>The resulting linear equation system <i>Ax = b</i> can be solved with several solvers. An iterative solvers with sparse and quadratic matrices support is implemented. The conjugate gradients method with (pcg) and without (cg) precondition. Additionally a direct Cholesky solver is available. This direct solver only work with normal quadratic matrices, so be careful using them with large maps (maps of size 10.000 cells will need more than one Gigabyte of RAM). The user should always prefer to use a sparse matrix solver.</p> <h2>EXAMPLE 1</h2>
<p>This small script creates a working groundwater flow area and data. It cannot be run in a lat/lon project. <br/>
</p>
<pre># set the region accordingly
g.region res=25 res3=25 t=100 b=0 n=1000 s=0 w=0 e=1000 -p3
#now create the input raster maps for a confined aquifer
r3.mapcalc expression=&quot;phead = if(row() == 1 &amp;&amp; depth() == 4, 50, 40)&quot;
r3.mapcalc expression=&quot;status = if(row() == 1 &amp;&amp; depth() == 4, 2, 1)&quot;
r3.mapcalc expression=&quot;well = if(row() == 20 &amp;&amp; col() == 20 &amp;&amp; depth() == 2, -0.25, 0)&quot;
r3.mapcalc expression=&quot;hydcond = 0.00025&quot;
r3.mapcalc expression=&quot;syield = 0.0001&quot;
r.mapcalc  expression=&quot;recharge = 0.0&quot;
r3.gwflow solver=cg phead=phead statuyield=status hc_x=hydcond hc_y=hydcond  \
   hc_z=hydcond sink=well yield=syield r=recharge output=gwresult dt=8640000 vx=vx vy=vy vz=vz budget=budget
# The data can be visualized with ParaView when exported with r3.out.vtk
r3.out.vtk -p in=gwresult,status,budget vector=vx,vy,vz out=/tmp/gwdata3d.vtk
#now load the data into ParaView
paraview --data=/tmp/gwdata3d.vtk
</pre> <h2>EXAMPLE 2</h2>
<p>This will create a nice 3D model with geological layer with different hydraulic conductivities. Make sure you are not in a lat/lon projection. <br/>
</p>
<pre># set the region accordingly
g.region res=15 res3=15 t=500 b=0 n=1000 s=0 w=0 e=1000
#now create the input raster maps for a confined aquifer
r3.mapcalc expression=&quot;phead = if(col() == 1 &amp;&amp; depth() == 33, 50, 40)&quot;
r3.mapcalc expression=&quot;status = if(col() == 1 &amp;&amp; depth() == 33, 2, 1)&quot;
r3.mapcalc expression=&quot;well = if(row() == 20 &amp;&amp; col() == 20 &amp;&amp; depth() == 3, -0.25, 0)&quot;
r3.mapcalc expression=&quot;well = if(row() == 50 &amp;&amp; col() == 50 &amp;&amp; depth() == 3, -0.25, well)&quot;
r3.mapcalc expression=&quot;hydcond = 0.0025&quot;
r3.mapcalc expression=&quot;hydcond = if(depth() &lt; 30 &amp;&amp; depth() &gt; 23 &amp;&amp; col() &lt; 60, 0.000025, hydcond)&quot;
r3.mapcalc expression=&quot;hydcond = if(depth() &lt; 20 &amp;&amp; depth() &gt; 13 &amp;&amp; col() &gt;  7, 0.000025, hydcond)&quot;
r3.mapcalc expression=&quot;hydcond = if(depth() &lt; 10 &amp;&amp; depth() &gt;  7 &amp;&amp; col() &lt; 60, 0.000025, hydcond)&quot;
r3.mapcalc expression=&quot;syield = 0.0001&quot;
r3.gwflow solver=cg phead=phead statuyield=status hc_x=hydcond hc_y=hydcond  \
   hc_z=hydcond sink=well yield=syield output=gwresult dt=8640000 vx=vx vy=vy vz=vz budget=budget
# The data can be visualized with paraview when exported with r3.out.vtk
r3.out.vtk -p in=gwresult,status,budget,hydcond,well vector=vx,vy,vz out=/tmp/gwdata3d.vtk
#now load the data into paraview
paraview --data=/tmp/gwdata3d.vtk
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.gwflow,</i> <i>r.solute.transport,</i> <i>r3.out.vtk</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert</p>
<p>This work is based on the Diploma Thesis of Sören Gebbert available here at Technical University Berlin, Germany.</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.gwflow source code (history)</p>
<p>Latest change: Monday Aug 25 05:52:25 2025 in commit: 8cc8db20996eb7558d53dc0ca50e942aa4902af6</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
