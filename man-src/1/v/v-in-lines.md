---
title: "v.in.lines(1)"
name: "v-in-lines"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-in-lines/"
description: "v.in.lines – Imports ASCII x,y[,z] coordinates as a series of lines."
---

<p><i></i><b>v.in.lines</b> - Imports ASCII x,y[,z] coordinates as a series of lines.</p> <h2>KEYWORDS</h2>
<p>vector, import, line, point</p> <h2>SYNOPSIS</h2>
<p>v.in.lines v.in.lines --help v.in.lines [-z] input=name output=name [separator=character] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-z</b></dt> 
<dd>Create a 3D line from 3 column data</dd> 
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
<dd>Name of input file (or &quot;-&quot; to read from stdin)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>Imports a stream of ASCII x,y[,z] coordinates as a line or series of lines.</p> <h2>NOTES</h2>
<p>Input ASCII coordinates are simply a series of &quot;x y&quot; data points. Lines are separated by a row containing &quot;NaN NaN&quot;.</p>
<p>The user can import 3D lines by providing 3 columns of data in the input stream and using the <b>-z</b> flag.</p>
<p>This script is a simple wrapper around the <i>v.in.mapgen</i> module.</p> <h2>EXAMPLE</h2>
<pre>v.in.lines in=- out=two_lines separator=, &lt;&lt;EOF
167.846717,-46.516653
167.846663,-46.516645
167.846656,-46.516644
167.846649,-46.516644
167.846642,-46.516643
NaN,NaN
167.846520,-46.516457
167.846528,-46.516461
167.846537,-46.516464
167.846535,-46.516486
167.846544,-46.516489
167.846552,-46.516493
EOF
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.graph,</i> <i>v.centroids,</i> <i>v.in.ascii,</i> <i>v.in.mapgen,</i> <i>v.in.region,</i> <i>v.out.ascii,</i> <i>r.in.poly</i> <i></i></p> <h2>AUTHOR</h2>
<p>Hamish Bowman <br/> Dunedin, New Zealand</p> <h2>SOURCE CODE</h2>
<p>Available at: v.in.lines source code (history)</p>
<p>Latest change: Tuesday Oct 21 09:57:14 2025 in commit: fb0165c2d021b7700528aca09c224847be871729</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
