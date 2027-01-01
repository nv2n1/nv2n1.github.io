---
title: "r.basins.fill(1)"
name: "r-basins-fill"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-basins-fill/"
description: "r.basins.fill – Generates watershed subbasins raster map."
---

<p><i></i><b>r.basins.fill</b> - Generates watershed subbasins raster map.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, watershed</p> <h2>SYNOPSIS</h2>
<p>r.basins.fill r.basins.fill --help r.basins.fill cnetwork=name tnetwork=name output=name number=integer [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>cnetwork</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input coded stream network raster map</dd> 
<dt><b>tnetwork</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input thinned ridge network raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>number</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Number of passes through the dataset</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.basins.fill</i> generates a raster map layer depicting subbasins, based on input raster map layers for the coded stream network (where each channel segment has been &quot;coded&quot; with a unique category value) and for the ridges within a given watershed. The raster map layer depicting ridges should include the ridge which defines the perimeter of the watershed. The coded stream network can be generated as part of the <i>r.watershed</i> program, but the map layer of ridges will need to be created by hand (for example, through digitizing done in <i>wxGUI vector digitizer</i>).</p>
<p>The resulting output raster map layer will code the subbasins with category values matching those of the channel segments passing through them. A user-supplied number of passes through the data is made in an attempt to fill in these subbasins. If the resulting map layer from this program appears to have holes within a subbasin, the program should be rerun with a higher number of passes.</p> <h2>NOTES</h2>
<p>The current geographic region setting is ignored. Instead, the geographic region for the entire input stream’s map layer is used.</p> <h2>SEE ALSO</h2>
<p>See Appendix A of the <b>GRASS</b> Tutorial: r.watershed for further details on the combined use of <i>r.basins.fill</i> and <i>r.watershed</i>.</p>
<p><i></i> <i>r.water.outlet,</i> <i>r.watershed,</i> <i>wxGUI vector digitizer</i> <i></i></p> <h2>AUTHORS</h2>
<p>Dale White, Dept. of Geography, Pennsylvania State University <br/> Larry Band, Dept. of Geography, University of Toronto, Canada</p> <h2>SOURCE CODE</h2>
<p>Available at: r.basins.fill source code (history)</p>
<p>Latest change: Tuesday Mar 04 21:25:20 2025 in commit: 9227329b2af8a13e1ab2730b5c863bf096510a46</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
