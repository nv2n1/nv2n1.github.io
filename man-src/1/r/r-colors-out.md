---
title: "r.colors.out(1)"
name: "r-colors-out"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-colors-out/"
description: "r.colors.out – Exports the color table associated with a raster map."
---

<p><i></i><b>r.colors.out</b> - Exports the color table associated with a raster map.</p> <h2>KEYWORDS</h2>
<p>raster, color table, export</p> <h2>SYNOPSIS</h2>
<p>r.colors.out r.colors.out --help r.colors.out [-p] map=name [rules=name] format=name color_format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of raster map</dd> 
<dt><b>rules</b>=<i>name</i></dt> 
<dd>Path to output rules file <br/> If not given write to standard output</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd> 
<dt><b>color_format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Color format <br/> Color format for output values. <br/> Options: <i>rgb, hex, hsv, triplet</i> <br/> Default: <i>hex</i> <br/> <b>rgb</b>: output color in RGB format <br/> <b>hex</b>: output color in HEX format <br/> <b>hsv</b>: output color in HSV format (experimental) <br/> <b>triplet</b>: output color in colon-separated RGB format</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.colors.out</i> allows the user to export the color table for a raster map to a file which is suitable as input to <i>r.colors</i>.</p> <h2>EXAMPLES</h2>
<pre>r.colors.out map=el_D782_6m rules=rules.txt
r.colors map=el_D783_6m rules=rules.txt
r.colors.out map=el_D782_6m rules=rules.json format=json
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.colors</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.colors.out source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
