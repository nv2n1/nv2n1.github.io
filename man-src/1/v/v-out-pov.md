---
title: "v.out.pov(1)"
name: "v-out-pov"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-out-pov/"
description: "v.out.pov – Converts GRASS x,y,z points to POV-Ray x,z,y format."
---

<p><i></i><b>v.out.pov</b> - Converts GRASS x,y,z points to POV-Ray x,z,y format.</p> <h2>KEYWORDS</h2>
<p>vector, export, output</p> <h2>SYNOPSIS</h2>
<p>v.out.pov v.out.pov --help v.out.pov input=name [layer=string] [type=string[,string,...]] output=name [size=string] [zmod=string] [objmod=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>-1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area, face, kernel</i> <br/> Default: <i>point,line,area,face</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output POV file</dd> 
<dt><b>size</b>=<i>string</i></dt> 
<dd>Radius of sphere for points and tube for lines <br/> May be also variable, e.g. grass_r. <br/> Default: <i>10</i></dd> 
<dt><b>zmod</b>=<i>string</i></dt> 
<dd>This string is appended to each z coordinate. Examples: ’*10’, ’+1000’, ’*10+100’, ’*exaggeration’</dd> 
<dt><b>objmod</b>=<i>string</i></dt> 
<dd>Object modifier (OBJECT_MODIFIER in POV-Ray documentation) <br/> Example: &quot;pigment { color red 0 green 1 blue 0 }&quot;</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.out.pov</i> converts GRASS vector data to POV-Ray format (www.povray.com)</p> <h2>EXAMPLE</h2>
<pre>v.out.pov input=vector3d output=vector3d.pov objmod=&quot;pigment { color red 0 green 1 blue 0 }&quot;
</pre>
<p>The generated file can be included in an existing .pov file with the following statement: <br/>
</p>
<pre>#include &quot;vector3d.pov&quot;
</pre> <h2>REFERENCES</h2>
<p>POV-Ray</p> <h2>SEE ALSO</h2>
<p><i>r.out.pov</i></p> <h2>AUTHOR</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: v.out.pov source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
