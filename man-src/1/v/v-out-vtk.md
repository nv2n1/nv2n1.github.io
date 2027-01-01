---
title: "v.out.vtk(1)"
name: "v-out-vtk"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-out-vtk/"
description: "v.out.vtk – Converts a vector map to VTK ASCII output."
---

<p><i></i><b>v.out.vtk</b> - Converts a vector map to VTK ASCII output.</p> <h2>KEYWORDS</h2>
<p>vector, export, output, VTK</p> <h2>SYNOPSIS</h2>
<p>v.out.vtk v.out.vtk --help v.out.vtk [-cn] input=name [layer=string] [output=name] [type=string[,string,...]] [precision=integer] [zscale=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Correct the coordinates to fit the VTK-OpenGL precision</dd> 
<dt><b>-n</b></dt> 
<dd>Export numeric attribute table fields as VTK scalar variables</dd> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output VTK file</dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, kernel, centroid, line, boundary, area, face</i> <br/> Default: <i>point,kernel,centroid,line,boundary,area,face</i></dd> 
<dt><b>precision</b>=<i>integer</i></dt> 
<dd>Number of significant digits</dd> 
<dt><b>zscale</b>=<i>float</i></dt> 
<dd>Scale factor for elevation <br/> Default: <i>1.0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.out.vtk</i> converts a GRASS vector map in binary format to the VTK ASCII output.</p>
<p>If the <b>output</b> parameter is not given, the output will be send to stdout.</p> <h2>NOTES</h2>
<p>The following vector types can be exported together in one VTK ascii file:</p> <ul> <li>point</li> <li>line</li> <li>centroid</li> <li>boundary</li> <li>area</li> <li>face</li>
</ul><p>Category data (cat) for the selected vector type and layer will be written as scalar data with name &quot;cat_{vectorname}&quot;. If no cat exists, the value will set to -1 as normal cat’s are always positive. If a vector has more categories in one layer, only the first category will be exported.
<br/>
3d vectors are supported by default. The created VTK data always includes x, y and z coordinates (z = 0 if not a 3d vector map). Note that you can easily convert your 2d vectors into 3d vectors with v.drape.
<br/>
Because of the 32bit limits of OpenGL which is used by VTK, visualisation errors may occur if the grass region contains coordinates greater than 1.000.000 and vector coordinates with 0.01 - 0.001 meters precisison. For this reason, the flag &quot;-c&quot; was added. The coordinates are transformed to smaller coordinates (by decreasing the coordinates with the region center).
<br/>
If the &quot;-c&quot; flag is used and the data should be visualised together with other data exported via *.out.vtk modules, be sure the &quot;-c&quot; flag was also set in these modules. But this will only work with data from the SAME location (The reference point for the coordinates transformation is based on the default region).
<br/>
The GRASS vector data is converted into the polydata format of VTK:</p><ul> <li><i>vtk Vertices</i> -- representing points and centroids</li> <li><i>vtk lines</i> -- representing lines and boundaries</li> <li><i>vtk polygons</i> -- representing areas and faces</li>
</ul> <p>The VTK file can be visualized with <i>VTK Toolkit</i>, <i>Paraview</i> and <i>MayaVi</i>.</p> <h3>Attention</h3>
<p>If areas or faces are exported, the data have to be triangulated within Paraview or MayaVi.</p> <h2>EXAMPLE</h2>
<p>Spearfish example:</p>
<p>Export the soils with cats in layer 1: <br/>
</p>
<pre>v.out.vtk input=soils type=area layer=1 output=/tmp/soils.vtk
</pre><p>Export the streams with cats in layer 1:
</p><pre>v.out.vtk input=streams type=line layer=1 output=/tmp/streams.vtk
</pre><p>Write the archsite vtk output to stdout with cats in layer 1:
</p><pre>v.out.vtk input=archsites type=point layer=1
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.out.ascii,</i> <i>r.out.vtk,</i> <i>r3.out.vtk</i> <i></i></p> <h2>AUTHOR</h2>
<p>Soeren Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: v.out.vtk source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
