---
title: "r3.colors.out(1)"
name: "r3-colors-out"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-colors-out/"
description: "r3.colors.out – Exports the color table associated with a 3D raster map."
---

<p><i></i><b>r3.colors.out</b> - Exports the color table associated with a 3D raster map.</p> <h2>KEYWORDS</h2>
<p>raster3d, color table, export</p> <h2>SYNOPSIS</h2>
<p>r3.colors.out r3.colors.out --help r3.colors.out [-p] map=name [rules=name] format=name color_format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of 3D raster map</dd> 
<dt><b>rules</b>=<i>name</i></dt> 
<dd>Path to output rules file <br/> If not given write to standard output</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd> 
<dt><b>color_format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Color format <br/> Color format for output values. <br/> Options: <i>rgb, hex, hsv, triplet</i> <br/> Default: <i>hex</i> <br/> <b>rgb</b>: output color in RGB format <br/> <b>hex</b>: output color in HEX format <br/> <b>hsv</b>: output color in HSV format (experimental) <br/> <b>triplet</b>: output color in colon-separated RGB format</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r3.colors.out</i> allows the user to export the color table for a 3D raste map to a file which is suitable as input to <i>r3.colors</i>.</p> <h2>EXAMPLES</h2>
<pre>r3.colors.out map=volume_1 rules=rules.txt
r3.colors map=volume_2 rules=rules.txt
r3.colors.out map=volume_1 rules=rules.json format=json
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.colors,</i> <i>r.colors.out,</i> <i>r3.colors</i> <i>v.colors,</i> <i>v.colors.out</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.colors.out source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:54:15 2026</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
