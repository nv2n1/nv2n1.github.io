---
title: "r.solute.transport(1)"
name: "r-solute-transport"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-solute-transport/"
description: "r.solute.transport – Numerical calculation program for transient, confined and unconfined solute transport in two dimensions"
---

<p><i></i><b>r.solute.transport</b> - Numerical calculation program for transient, confined and unconfined solute transport in two dimensions</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, solute transport</p> <h2>SYNOPSIS</h2>
<p>r.solute.transport r.solute.transport --help r.solute.transport [-fc] c=name phead=name hc_x=name hc_y=name status=name diff_x=name diff_y=name [q=name] [cin=name] cs=name rd=name nf=name top=name bottom=name output=name [vx=name] [vy=name] dtime=float [maxit=integer] [error=float] [solver=name] [relax=float] [al=float] [at=float] [loops=float] [stab=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Use a full filled quadratic linear equation system, default is a sparse linear equation system.</dd> 
<dt><b>-c</b></dt> 
<dd>Use the Courant-Friedrichs-Lewy criteria for time step calculation</dd> 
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
<dt><b>c</b>=<i>name</i> <b>[required]</b></dt> 
<dd>The initial concentration in [kg/m^3]</dd> 
<dt><b>phead</b>=<i>name</i> <b>[required]</b></dt> 
<dd>The piezometric head in [m]</dd> 
<dt><b>hc_x</b>=<i>name</i> <b>[required]</b></dt> 
<dd>The x-part of the hydraulic conductivity tensor in [m/s]</dd> 
<dt><b>hc_y</b>=<i>name</i> <b>[required]</b></dt> 
<dd>The y-part of the hydraulic conductivity tensor in [m/s]</dd> 
<dt><b>status</b>=<i>name</i> <b>[required]</b></dt> 
<dd>The status for each cell, = 0 - inactive cell, 1 - active cell, 2 - dirichlet- and 3 - transfer boundary condition</dd> 
<dt><b>diff_x</b>=<i>name</i> <b>[required]</b></dt> 
<dd>The x-part of the diffusion tensor in [m^2/s]</dd> 
<dt><b>diff_y</b>=<i>name</i> <b>[required]</b></dt> 
<dd>The y-part of the diffusion tensor in [m^2/s]</dd> 
<dt><b>q</b>=<i>name</i></dt> 
<dd>Groundwater sources and sinks in [m^3/s]</dd> 
<dt><b>cin</b>=<i>name</i></dt> 
<dd>Concentration sources and sinks bounded to a water source or sink in [kg/s]</dd> 
<dt><b>cs</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Concentration of inner sources and inner sinks in [kg/s] (i.e. a chemical reaction)</dd> 
<dt><b>rd</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Retardation factor [-]</dd> 
<dt><b>nf</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Effective porosity [-]</dd> 
<dt><b>top</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Top surface of the aquifer in [m]</dd> 
<dt><b>bottom</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Bottom surface of the aquifer in [m]</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>The resulting concentration of the numerical solute transport calculation will be written to this map. [kg/m^3]</dd> 
<dt><b>vx</b>=<i>name</i></dt> 
<dd>Calculate and store the groundwater filter velocity vector part in x direction [m/s]</dd> 
<dt><b>vy</b>=<i>name</i></dt> 
<dd>Calculate and store the groundwater filter velocity vector part in y direction [m/s]</dd> 
<dt><b>dtime</b>=<i>float</i> <b>[required]</b></dt> 
<dd>The calculation time in seconds <br/> Default: <i>86400</i></dd> 
<dt><b>maxit</b>=<i>integer</i></dt> 
<dd>Maximum number of iteration used to solve the linear equation system <br/> Default: <i>10000</i></dd> 
<dt><b>error</b>=<i>float</i></dt> 
<dd>Error break criteria for iterative solver <br/> Default: <i>0.000001</i></dd> 
<dt><b>solver</b>=<i>name</i></dt> 
<dd>The type of solver which should solve the linear equation system <br/> Options: <i>gauss, lu, jacobi, sor, bicgstab</i> <br/> Default: <i>bicgstab</i></dd> 
<dt><b>relax</b>=<i>float</i></dt> 
<dd>The relaxation parameter used by the jacobi and sor solver for speedup or stabilizing <br/> Default: <i>1</i></dd> 
<dt><b>al</b>=<i>float</i></dt> 
<dd>The longditudinal dispersivity length. [m] <br/> Default: <i>0.0</i></dd> 
<dt><b>at</b>=<i>float</i></dt> 
<dd>The transversal dispersivity length. [m] <br/> Default: <i>0.0</i></dd> 
<dt><b>loops</b>=<i>float</i></dt> 
<dd>Use this number of time loops if the CFL flag is off. The timestep will become dt/loops. <br/> Default: <i>1</i></dd> 
<dt><b>stab</b>=<i>string</i></dt> 
<dd>Set the flow stabilizing scheme (full or exponential upwinding). <br/> Options: <i>full, exp</i> <br/> Default: <i>full</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>This numerical program calculates numerical implicit transient and steady state solute transport in porous media in the saturated zone of an aquifer. The computation is based on raster maps and the current region settings. All initial- and boundary-conditions must be provided as raster maps. The unit of the coordinate reference system must be meters. <br/>
</p>
<p>This module is sensitive to mask settings. All cells which are outside the mask are ignored and handled as no flow boundaries. <br/> This module calculates the concentration of the solution and optional the velocity field, based on the hydraulic conductivity, the effective porosity and the initial piecometric heads. The vector components can be visualized with paraview if they are exported with r.out.vtk. <br/> Use r.gwflow to compute the piezometric heights of the aquifer. The piezometric heights and the hydraulic conductivity are used to compute the flow direction and the mean velocity of the groundwater. This is the base of the solute transport computation. <br/> The solute transport will always be calculated transient. For stady state computation set the timestep to a large number (billions of seconds). <br/> To reduce the numerical dispersion, which is a consequence of the convection term and the finite volume discretization, you can use small time steps and choose between full and exponential upwinding.</p> <h2>NOTES</h2>
<p>The solute transport calculation is based on a diffusion/convection partial differential equation and a numerical implicit finite volume discretization. Specific for this kind of differential equation is the combination of a diffusion/dispersion term and a convection term. The discretization results in an unsymmetric linear equation system in form of <i>Ax = b</i>, which must be solved. The solute transport partial differential equation is of the following form:</p>
<p>(dc/dt)*R = div ( D grad c - uc) + cs -q/nf(c - c_in)</p> <ul> <li>c -- the concentration [kg/m^3]</li> <li>u -- vector of mean groundwater flow velocity</li> <li>dt -- the time step for transient calculation in seconds [s]</li> <li>R -- the linear retardation coefficient [-]</li> <li>D -- the diffusion and dispersion tensor [m^2/s]</li> <li>cs -- inner concentration sources/sinks [kg/m^3]</li> <li>c_in -- the solute concentration of influent water [kg/m^3]</li> <li>q -- inner well sources/sinks [m^3/s]</li> <li>nf -- the effective porosity [-]</li>
</ul><p><br/>
Three different boundary conditions are implemented, the Dirichlet, Transmission and Neumann conditions. The calculation and boundary status of single cells can be set with the status map. The following states are supported:</p><ul> <li>0 == inactive - the cell with status 0 will not be calculated, active cells will have a no flow boundary to an inactive cell</li> <li>1 == active - this cell is used for sloute transport calculation, inner sources can be defined for those cells</li> <li>2 == Dirichlet - cells of this type will have a fixed concentration value which do not change over time</li> <li>3 == Transmission - cells of this type should be placed on out-flow boundaries to assure the flow of the solute stream out</li>
</ul><p><br/>
Note that all required raster maps are read into main memory. Additionally the linear equation system will be allocated, so the memory consumption of this module rapidely grow with the size of the input maps.
<br/>
The resulting linear equation system <i>Ax = b</i> can be solved with several solvers. Several iterative solvers with unsymmetric sparse and quadratic matrices support are implemented. The jacobi method, the Gauss-Seidel method and the biconjugate gradients-stabilized (bicgstab) method. Additionally a direct Gauss solver and LU solver are available. Those direct solvers only work with quadratic matrices, so be careful using them with large maps (maps of size 10.000 cells will need more than one gigabyte of ram). Always prefer a sparse matrix solver.</p><h2>EXAMPLE</h2>
<p>Use this small python script to create a working groundwater flow / solute transport area and data. Make sure you are not in a lat/lon projection. <br/>
</p>
<pre>#!/usr/bin/env python3
# This is an example script how groundwater flow and solute transport are
# computed within GRASS
import sys
import os
import grass.script as gs
# Overwrite existing maps
gs.run_command(&quot;g.gisenv&quot;, set=&quot;OVERWRITE=1&quot;)
gs.message(_(&quot;Set the region&quot;))
# The area is 200m x 100m with a cell size of 1m x 1m
gs.run_command(&quot;g.region&quot;, res=1, res3=1, t=10, b=0, n=100, s=0, w=0, e=200)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;phead = if(col() == 1 , 50, 40)&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;phead = if(col() ==200  , 45 + row()/40, phead)&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;status = if(col() == 1 || col() == 200 , 2, 1)&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;well = if((row() == 50 &amp;&amp; col() == 175) || (row() == 10 &amp;&amp; col() == 135) , -0.001, 0)&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;hydcond = 0.00005&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;recharge = 0&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;top_conf = 20&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;bottom = 0&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;poros = 0.17&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;syield = 0.0001&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;null = 0.0&quot;)
gs.message(_(&quot;Compute a steady state groundwater flow&quot;))
gs.run_command(&quot;r.gwflow&quot;, solver=&quot;cg&quot;, top=&quot;top_conf&quot;, bottom=&quot;bottom&quot;, phead=&quot;phead&quot;,\
  status=&quot;status&quot;, hc_x=&quot;hydcond&quot;, hc_y=&quot;hydcond&quot;, q=&quot;well&quot;, s=&quot;syield&quot;,\
  recharge=&quot;recharge&quot;, output=&quot;gwresult_conf&quot;, dt=8640000000000, type=&quot;confined&quot;)
gs.message(_(&quot;generate the transport data&quot;))
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;c = if(col() == 15 &amp;&amp; row() == 75 , 500.0, 0.0)&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;cs = if(col() == 15 &amp;&amp; row() == 75 , 0.0, 0.0)&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;tstatus = if(col() == 1 || col() == 200 , 3, 1)&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;diff = 0.0000001&quot;)
gs.run_command(&quot;r.mapcalc&quot;, expression=&quot;R = 1.0&quot;)
# Compute the initial state
gs.run_command(&quot;r.solute.transport&quot;, solver=&quot;bicgstab&quot;, top=&quot;top_conf&quot;,\
  bottom=&quot;bottom&quot;, phead=&quot;gwresult_conf&quot;, status=&quot;tstatus&quot;, hc_x=&quot;hydcond&quot;, hc_y=&quot;hydcond&quot;,\
  rd=&quot;R&quot;, cs=&quot;cs&quot;, q=&quot;well&quot;, nf=&quot;poros&quot;, output=&quot;stresult_conf_0&quot;, dt=3600, diff_x=&quot;diff&quot;,\
  diff_y=&quot;diff&quot;, c=&quot;c&quot;, al=0.1, at=0.01)
# Compute the solute transport for 300 days in 10 day steps
for dt in range(30):
    gs.run_command(&quot;r.solute.transport&quot;, solver=&quot;bicgstab&quot;, top=&quot;top_conf&quot;,\
    bottom=&quot;bottom&quot;, phead=&quot;gwresult_conf&quot;, status=&quot;tstatus&quot;, hc_x=&quot;hydcond&quot;, hc_y=&quot;hydcond&quot;,\
    rd=&quot;R&quot;, cs=&quot;cs&quot;, q=&quot;well&quot;, nf=&quot;poros&quot;, output=&quot;stresult_conf_&quot; + str(dt + 1), dt=864000, diff_x=&quot;diff&quot;,\
    diff_y=&quot;diff&quot;, c=&quot;stresult_conf_&quot; + str(dt), al=0.1, at=0.01)
</pre> <h2>SEE ALSO</h2>
<p><i>r.gwflow</i> <br/> <i>r3.gwflow</i> <br/> <i>r.out.vtk</i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert</p>
<p>This work is based on the Diploma Thesis of Sören Gebbert available here at Technical University Berlin in Germany.</p> <h2>SOURCE CODE</h2>
<p>Available at: r.solute.transport source code (history)</p>
<p>Latest change: Wednesday May 21 09:11:03 2025 in commit: 45102055f4f205276ad5f85b5775b70c6583a26f</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
