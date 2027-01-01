---
title: "v.colors.out(1)"
name: "v-colors-out"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-colors-out/"
description: "v.colors.out – Exports the color table associated with a vector map."
---

<p><i></i><b>v.colors.out</b> - Exports the color table associated with a vector map.</p> <h2>KEYWORDS</h2>
<p>vector, color table, export</p> <h2>SYNOPSIS</h2>
<p>v.colors.out v.colors.out --help v.colors.out [-p] map=name [layer=string] [rules=name] [column=name] format=name color_format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Output values as percentages</dd> 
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
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>rules</b>=<i>name</i></dt> 
<dd>Path to output rules file <br/> If not given write to standard output</dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>Name of attribute (numeric) column to which refer color rules <br/> If not given, color rules refer to categories</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd> 
<dt><b>color_format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Color format <br/> Color format for output values. <br/> Options: <i>rgb, hex, hsv, triplet</i> <br/> Default: <i>hex</i> <br/> <b>rgb</b>: output color in RGB format <br/> <b>hex</b>: output color in HEX format <br/> <b>hsv</b>: output color in HSV format (experimental) <br/> <b>triplet</b>: output color in colon-separated RGB format</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.colors.out</i> allows the user to export the color table for a vector map to a file which is suitable as input to <i>v.colors</i>.</p> <h2>EXAMPLES</h2>
<pre>v.colors.out map=soils_general rules=rules.txt
v.colors map=soils_wake rules=rules.txt
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.colors,</i> <i>r.colors,</i> <i>r3.colors,</i> <i>r.colors.out,</i> <i>r3.colors.out</i> <i></i></p> <h2>AUTHOR</h2>
<p>Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: v.colors.out source code (history)</p>
<p>Latest change: Thursday Oct 23 20:57:28 2025 in commit: 938e5b09359caaeb9cfd62cb2c7e847218001627</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
