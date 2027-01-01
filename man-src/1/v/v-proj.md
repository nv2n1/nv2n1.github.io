---
title: "v.proj(1)"
name: "v-proj"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-proj/"
description: "v.proj – Re-projects a vector map from one project to the current project."
---

<p><i></i><b>v.proj</b> - Re-projects a vector map from one project to the current project.</p> <h2>KEYWORDS</h2>
<p>vector, projection, transformation, import</p> <h2>SYNOPSIS</h2>
<p>v.proj v.proj --help v.proj [-lzwb] project=name [mapset=name] [input=name] [dbase=path] [smax=float] [output=name] [pipeline=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-l</b></dt> 
<dd>List vector maps in input mapset and exit</dd> 
<dt><b>-z</b></dt> 
<dd>Assume z coordinate is ellipsoidal height and transform if possible <br/> 3D vector maps only</dd> 
<dt><b>-w</b></dt> 
<dd>Disable wrapping to -180,180 for latlon output <br/> Latlon output only, default is -180,180</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build vector topology <br/> Recommended for massive point projection</dd> 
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
<dt><b>project</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Project (location) containing input vector map <br/> Project name (not path to project)</dd> 
<dt><b>mapset</b>=<i>name</i></dt> 
<dd>Mapset containing input vector map <br/> Default: name of current mapset</dd> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of input vector map to re-project</dd> 
<dt><b>dbase</b>=<i>path</i></dt> 
<dd>Path to GRASS database of input project <br/> Default: path to the current GRASS database</dd> 
<dt><b>smax</b>=<i>float</i></dt> 
<dd>Maximum segment length in meters in output vector map <br/> Increases accuracy of reprojected shapes, disable with smax=0 <br/> Default: <i>10000</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output vector map (default: input)</dd> 
<dt><b>pipeline</b>=<i>string</i></dt> 
<dd>PROJ pipeline for coordinate transformation</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.proj</i> allows a user to convert a vector map in a specified mapset of a specified project (different from current) with coordinate reference system (CRS) of source project to the vector map in a current mapset of current project with CRS of current project (both CRSs are defined in their corresponding projects). The CRS information can be viewed and managed with <i>g.proj</i>.</p>
<p>For an introduction to map CRSs (and the PROJ library), see the manual page of r.proj.</p> <h2>NOTES</h2>
<p>If <b>output</b> is not specified it is set to be the same as input map name. <br/> If <b>mapset</b> is not specified, its name is assumed to be the same as the current mapset’s name. <br/> If <b>dbase</b> is not specified it is assumed to be the current database. The user only has to specify <b>dbase</b> if the source project is stored in another separate GRASS database. <br/> If <b>smax</b> is set to <b>0</b> the automated vertex densification is disabled (not recommended).</p>
<p><i>v.proj</i> supports general datum transformations, making use of the <i>PROJ</i> co-ordinate system translation library.</p>
<p>When projecting into a latlon project, east coordinates are wrapped by the proj4 library to fit into the range -180,180. This is in most cases appropriate, but can cause errors the input vector crosses the datum line at 180E/W. In this case wrapping of east coordinates to -180,180 needs to be disabled with the <b>-w</b> flag.</p>
<p>When reprojecting massive point clouds for which topology is not necessary, the user can set the <b>-b</b> flag to suppress the building of topology of the output map.</p>
<p>In order to preserve spatial detail, <i>v.proj</i> performs automated vertex densification (as an alternative, <i>v.split</i> could be used before reprojecting. Without vertex densification, depending on the source and target CRS (Coordinate Reference System), geometries can be substantially deformed (straight lines become curves, squares become trapezoids, etc). The densification of linear features can help to avoid topological errors.</p> <h2>EXAMPLE</h2>
<p>Reprojection of a vector map from another project (and mapset) into the current mapset: <br/>
</p>
<pre>v.proj in=mymap project=latlong mapset=user1
</pre> <h2>REFERENCES</h2>
<dl> 
<dt><b>1</b></dt> 
<dd>Evenden, G.I. (1990) Cartographic projection procedures for the UNIX environment - a user’s manual. USGS Open-File Report 90-284 (OF90-284.pdf) See also there: Interim Report and 2nd Interim Report on Release 4, Evenden 1994).</dd> 
<dt><b>2</b></dt> 
<dd>Richards, John A. (1993), Remote Sensing Digital Image Analysis, Springer-Verlag, Berlin, 2nd edition.</dd>
</dl>
<p>PROJ: Projection/datum support library.</p>
<p><b>Further reading</b></p> <ul> <li>ASPRS Grids and Datum</li> <li>Projections Transform List (PROJ)</li> <li>Coordinate operations by PROJ (projections, conversions, transformations, pipeline operator)</li> <li>MapRef - The Collection of Map Projections and Reference Systems for Europe</li> <li>Information and Service System for European Coordinate Reference Systems - CRS</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>g.proj,</i> <i>m.proj,</i> <i>r.proj,</i> <i>i.rectify,</i> <i>r.stats,</i> <i>v.sample,</i> <i>v.split,</i> <i>v.surf.idw,</i> <i>v.surf.rst</i> <i></i></p> <h2>AUTHORS</h2>
<p>Irina Kosinovsky, US ARMY CERL <br/> M.L. Holko, USDA, SCS, NHQ-CGIS <br/> R.L. Glenn, USDA, SCS, NHQ-CGIS</p> <h2>SOURCE CODE</h2>
<p>Available at: v.proj source code (history)</p>
<p>Latest change: Monday Dec 08 21:47:55 2025 in commit: d3c6479bef77a58e3b5d85259303dbfb9c1babe8</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
