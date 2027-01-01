---
title: "r.gwflow(1)"
name: "r-gwflow"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-gwflow/"
description: "r.gwflow – Numerical calculation program for transient, confined and unconfined groundwater flow in two dimensions."
---

<p><i></i><b>r.gwflow</b> - Numerical calculation program for transient, confined and unconfined groundwater flow in two dimensions.</p> <h2>KEYWORDS</h2>
<p>raster, groundwater flow, hydrology</p> <h2>SYNOPSIS</h2>
<p>r.gwflow r.gwflow --help r.gwflow [-f] phead=name status=name hc_x=name hc_y=name [q=name] s=name [recharge=name] top=name bottom=name output=name [vx=name] [vy=name] [budget=name] type=string [river_bed=name] [river_head=name] [river_leak=name] [drain_bed=name] [drain_leak=name] dtime=float [maxit=integer] [maxit=integer] [error=float] [solver=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Allocate a full quadratic linear equation system, default is a sparse linear equation system.</dd> 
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
<dd>Name of input raster map with initial piezometric head in [m]</dd> 
<dt><b>status</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map providing boundary condition status: 0-inactive, 1-active, 2-dirichlet</dd> 
<dt><b>hc_x</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map with x-part of the hydraulic conductivity tensor in [m/s]</dd> 
<dt><b>hc_y</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map with y-part of the hydraulic conductivity tensor in [m/s]</dd> 
<dt><b>q</b>=<i>name</i></dt> 
<dd>Name of input raster map with water sources and sinks in [m^3/s]</dd> 
<dt><b>s</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map with storativity for confined or effective porosity for unconfined groundwater flow booth in [-]</dd> 
<dt><b>recharge</b>=<i>name</i></dt> 
<dd>Recharge input raster map e.g: 6*10^-9 per cell in [m^3/s*m^2]</dd> 
<dt><b>top</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map describing the top surface of the aquifer in [m]</dd> 
<dt><b>bottom</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map describing the bottom surface of the aquifer in [m]</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output raster map storing the numerical result [m]</dd> 
<dt><b>vx</b>=<i>name</i></dt> 
<dd>Output raster map to store the groundwater filter velocity vector part in x direction [m/s]</dd> 
<dt><b>vy</b>=<i>name</i></dt> 
<dd>Output raster map to store the groundwater filter velocity vector part in y direction [m/s]</dd> 
<dt><b>budget</b>=<i>name</i></dt> 
<dd>Output raster map to store the groundwater budget for each cell [m^3/s]</dd> 
<dt><b>type</b>=<i>string</i> <b>[required]</b></dt> 
<dd>The type of groundwater flow <br/> Options: <i>confined, unconfined</i> <br/> Default: <i>confined</i></dd> 
<dt><b>river_bed</b>=<i>name</i></dt> 
<dd>Name of input raster map providing the height of the river bed in [m]</dd> 
<dt><b>river_head</b>=<i>name</i></dt> 
<dd>Name of input raster map providing the water level (head) of the river with leakage connection in [m]</dd> 
<dt><b>river_leak</b>=<i>name</i></dt> 
<dd>Name of input raster map providing the leakage coefficient of the river bed in [1/s].</dd> 
<dt><b>drain_bed</b>=<i>name</i></dt> 
<dd>Name of input raster map providing the height of the drainage bed in [m]</dd> 
<dt><b>drain_leak</b>=<i>name</i></dt> 
<dd>Name of input raster map providing the leakage coefficient of the drainage bed in [1/s]</dd> 
<dt><b>dtime</b>=<i>float</i> <b>[required]</b></dt> 
<dd>The calculation time in seconds <br/> Default: <i>86400</i></dd> 
<dt><b>maxit</b>=<i>integer</i></dt> 
<dd>Maximum number of iteration used to solve the linear equation system <br/> Default: <i>10000</i></dd> 
<dt><b>maxit</b>=<i>integer</i></dt> 
<dd>The maximum number of iterations in the linearization approach <br/> Default: <i>25</i></dd> 
<dt><b>error</b>=<i>float</i></dt> 
<dd>Error break criteria for iterative solver <br/> Default: <i>0.000001</i></dd> 
<dt><b>solver</b>=<i>name</i></dt> 
<dd>The type of solver which should solve the symmetric linear equation system <br/> Options: <i>cg, pcg, cholesky</i> <br/> Default: <i>cg</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.gwflow</i> is a numerical program which calculates implicit transient, confined and unconfined groundwater flow in two dimensions based on raster maps and the current region settings. All initial and boundary conditions must be provided as raster maps. The unit of the current project’s coordinate reference system must be meters.</p>
<p>This module is sensitive to mask settings. All cells which are outside the mask are ignored and handled as no flow boundaries.</p>

<table> <tr> <td><i>Workflow of r.gwflow</i></td> </tr>
</table>
<p><i>r.gwflow</i> calculates the piezometric head and optionally the water budget and the filter velocity field, based on the hydraulic conductivity and the piezometric head. The vector components can be visualized with paraview if they are exported with <i>r.out.vtk</i>. <br/> The groundwater flow will always be calculated transient. For stady state computation set the timestep to a large number (billions of seconds) or set the storativity/ effective porosity raster map to zero. <br/> The water budget is calculated for each non inactive cell. The sum of the budget for each non inactive cell must be near zero. This is an indicator of the quality of the numerical result.</p> <h2>NOTES</h2>
<p>The groundwater flow calculation is based on Darcy’s law and a numerical implicit finite volume discretization. The discretization results in a symmetric and positive definite linear equation system in form of <i>Ax = b</i>, which must be solved. The groundwater flow partial differential equation is of the following form:</p>
<p>(dh/dt)*S = div (K grad h) + q</p>
<p>In detail for 2 dimensions:</p>
<p>(dh/dt)*S = Kxx * (d^2h/dx^2) + Kyy * (d^2h/dy^2) + q</p> <ul> <li>h -- the piezometric head im [m]</li> <li>dt -- the time step for transient calculation in [s]</li> <li>S -- the specific storage [1/m]</li> <li>Kxx -- the hydraulic conductivity tensor part in x direction in [m/s]</li> <li>Kyy -- the hydraulic conductivity tensor part in y direction in [m/s]</li> <li>q - inner source/sink in meter per second [1/s]</li>
</ul> <p>Confined and unconfined groundwater flow is supported. Be aware that the storativity input parameter is handled differently in case of unconfined flow. Instead of the storativity, the effective porosity is expected.</p>
<p>To compute unconfined groundwater flow, a simple Picard based linearization scheme is used to solve the resulting non-linear equation system.</p>
<p>Two different boundary conditions are implemented, the Dirichlet and Neumann conditions. By default the calculation area is surrounded by homogeneous Neumann boundary conditions. The calculation and boundary status of single cells must be set with a status map, the following states are supported:</p> <ul> <li>0 == inactive - the cell with status 0 will not be calculated, active cells will have a no flow boundary to this cell</li> <li>1 == active - this cell is used for groundwater flow calculation, inner sources and recharge can be defined for those cells</li> <li>2 == Dirichlet - cells of this type will have a fixed piezometric head value which do not change over the time</li>
</ul><p><br/>
Note that all required raster maps are read into main memory. Additionally the linear equation system will be allocated, so the memory consumption of this module rapidely grow with the size of the input maps.
<br/>
The resulting linear equation system <i>Ax = b</i> can be solved with several solvers. An iterative solvers with sparse and quadratic matrices support is implemented. The conjugate gradients method with (pcg) and without (cg) precondition. Additionally a direct Cholesky solver is available. This direct solver only work with normal quadratic matrices, so be careful using them with large maps (maps of size 10.000 cells will need more than one gigabyte of RAM). Always prefer a sparse matrix solver.</p><h2>EXAMPLE</h2>
<p>Use this small script to create a working groundwater flow area and data. Make sure you are not in a lat/lon projection. It includes drainage and river input as well. <br/>
</p>
<pre># set the region accordingly
g.region res=25 res3=25 t=100 b=0 n=1000 s=0 w=0 e=1000 -p3
#now create the input raster maps for confined and unconfined aquifers
r.mapcalc expression=&quot;phead = if(row() == 1 , 50, 40)&quot;
r.mapcalc expression=&quot;status = if(row() == 1 , 2, 1)&quot;
r.mapcalc expression=&quot;well = if(row() == 20 &amp;&amp; col() == 20 , -0.01, 0)&quot;
r.mapcalc expression=&quot;hydcond = 0.00025&quot;
r.mapcalc expression=&quot;recharge = 0&quot;
r.mapcalc expression=&quot;top_conf = 20.0&quot;
r.mapcalc expression=&quot;top_unconf = 70.0&quot;
r.mapcalc expression=&quot;bottom = 0.0&quot;
r.mapcalc expression=&quot;null = 0.0&quot;
r.mapcalc expression=&quot;poros = 0.15&quot;
r.mapcalc expression=&quot;s = 0.0001&quot;
# The maps of the river
r.mapcalc expression=&quot;river_bed = if(col() == 35 , 48, null())&quot;
r.mapcalc expression=&quot;river_head = if(col() == 35 , 49, null())&quot;
r.mapcalc expression=&quot;river_leak = if(col() == 35 , 0.0001, null())&quot;
# The maps of the drainage
r.mapcalc expression=&quot;drain_bed = if(col() == 5 , 48, null())&quot;
r.mapcalc expression=&quot;drain_leak = if(col() == 5 , 0.01, null())&quot;
#confined groundwater flow with cg solver and sparse matrix, river and drain
#do not work with this confined aquifer (top == 20m)
r.gwflow solver=cg top=top_conf bottom=bottom phead=phead status=status \
  hc_x=hydcond hc_y=hydcond q=well s=s recharge=recharge output=gwresult_conf \
  dt=8640000 type=confined vx=gwresult_conf_velocity_x vy=gwresult_conf_velocity_y budget=budget_conf
#unconfined groundwater flow with cg solver and sparse matrix, river and drain are enabled
# We use the effective porosity as storativity parameter
r.gwflow solver=cg top=top_unconf bottom=bottom phead=phead \
  status=status hc_x=hydcond hc_y=hydcond q=well s=poros recharge=recharge \
  river_bed=river_bed river_head=river_head river_leak=river_leak \
  drain_bed=drain_bed drain_leak=drain_leak \
  output=gwresult_unconf dt=8640000 type=unconfined vx=gwresult_unconf_velocity_x \
  budget=budget_unconf vy=gwresult_unconf_velocity_y
# The data can be visulaized with paraview when exported with r.out.vtk
r.out.vtk -p in=gwresult_conf,status vector=gwresult_conf_velocity_x,gwresult_conf_velocity_y,null \
  out=/tmp/gwdata_conf2d.vtk
r.out.vtk -p elevation=gwresult_unconf in=gwresult_unconf,status vector=gwresult_unconf_velocity_x,gwresult_unconf_velocity_y,null \
  out=/tmp/gwdata_unconf2d.vtk
#now load the data into paraview
paraview --data=/tmp/gwdata_conf2d.vtk &amp;
paraview --data=/tmp/gwdata_unconf2d.vtk &amp;
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.solute.transport,</i> <i>r3.gwflow,</i> <i>r.out.vtk</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert</p>
<p>This work is based on the Diploma Thesis of Sören Gebbert available here at Technical University Berlin in Germany.</p> <h2>SOURCE CODE</h2>
<p>Available at: r.gwflow source code (history)</p>
<p>Latest change: Monday Sep 22 11:13:25 2025 in commit: a5c4755b0a03d6c2396fbe584bd44f5c81817575</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
