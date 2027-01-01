---
title: "r.mapcalc.simple(1)"
name: "r-mapcalc-simple"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-mapcalc-simple/"
description: "r.mapcalc.simple – Calculates a new raster map from a simple r.mapcalc expression."
---

<p><i></i><b>r.mapcalc.simple</b> - Calculates a new raster map from a simple r.mapcalc expression.</p> <h2>KEYWORDS</h2>
<p>raster, algebra, simple</p> <h2>SYNOPSIS</h2>
<p>r.mapcalc.simple r.mapcalc.simple --help r.mapcalc.simple [-sqc] expression=string [a=name] [b=name] [c=name] [d=name] [e=name] [f=name] output=name [seed=integer] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Generate random seed (result is non-deterministic)</dd> 
<dt><b>-q</b></dt> 
<dd>Quote the map names</dd> 
<dt><b>-c</b></dt> 
<dd>Case sensitive variable names</dd> 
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
<dt><b>expression</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Formula (e.g. A-B or A*C+B)</dd> 
<dt><b>a</b>=<i>name</i></dt> 
<dd>Name of input A raster map</dd> 
<dt><b>b</b>=<i>name</i></dt> 
<dd>Name of input B raster map</dd> 
<dt><b>c</b>=<i>name</i></dt> 
<dd>Name of input C raster map</dd> 
<dt><b>d</b>=<i>name</i></dt> 
<dd>Name of input D raster map</dd> 
<dt><b>e</b>=<i>name</i></dt> 
<dd>Name of input E raster map</dd> 
<dt><b>f</b>=<i>name</i></dt> 
<dd>Name of input F raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>seed</b>=<i>integer</i></dt> 
<dd>Seed for rand() function</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.mapcalc.simple</i> provides a wrapper to <i>r.mapcalc</i>. Up to 6 maps can be combined using simple expressions.</p>
<p>The general syntax for the <b>expression</b> follows <i>r.mapcalc</i> expression format, for example, A + B or exp(A + B) are valid. The variables A, B, ..., F represent raster maps which are provided as options <b>a</b>, <b>b</b>, ..., <b>f</b>.</p>
<p>The result name, i.e. the output raster map, is provided using the option <b>output</b> and, unlike <i>r.mapcalc</i> it is not part of the expression.</p>
<p>This module is meant for convenience (for users and programmers) while the <i>r.mapcalc</i> module is a better choice for more complex expressions and advanced usage.</p> <h2>NOTES</h2>
<p>Differences to <i>r.mapcalc</i> module:</p> <ul> <li>The input raster map names and the output map raster name are separate from the expression (formula) which uses generic variable names (A, B, C, ...).</li> <li>The output raster name is not included in the expression.</li> <li>The expression is expected to be a single short one liner without the function eval().</li>
</ul><p>Differences to <i>r.mapcalc.simple</i> module in GRASS GIS 5 and 6:</p><ul> <li>The primary purpose is not being a GUI front end to <i>r.mapcalc</i>, but a wrapper which allows easy building of interfaces to <i>r.mapcalc</i> (including GUIs).</li> <li>Whitespace (most notably spaces) are allowed (in the same way as for <i>r.mapcalc</i>).</li> <li>The variable names are case-insensitive to allow the original uppercase as well as lowercase as in option names (unless the <b>-c</b> flag is used).</li> <li>Option names for each map are just one letter (not amap, etc.).</li> <li>Output option name is <b>output</b> as for other modules (not outfile).</li> <li>Raster map names can be optionally quoted (the <b>-q</b> flag).</li> <li>There is no expert mode (which was just running <i>r.mapcalc</i>).</li> <li>The <b>expression</b> option is first, so it is possible to omit its name in the command line (just like with <i>r.mapcalc</i>).</li> <li>Overwriting of outputs is done in the same way as with other modules, so there is no flag to not overwrite outputs.</li>
</ul> <h2>EXAMPLES</h2> <h3>Basic examples</h3>
<pre>r.mapcalc.simple expression=&quot;0&quot; output=zeros
r.mapcalc.simple expression=&quot;1&quot; output=ones
r.mapcalc.simple expression=&quot;2&quot; output=twos
</pre><pre>r.mapcalc.simple expression=&quot;A + B + C&quot; a=zeros b=ones c=twos output=result1
</pre><pre>r.mapcalc.simple expression=&quot;(A * B) / 2 + 3 * C&quot; a=zeros b=ones c=twos output=result2
</pre><p><i>Figure: r.mapcalc.simple graphical user interface</i></p> <h3>Example expressions</h3>
<p>Addition: <br/>
</p>
<pre>A + B
</pre>
<p>No spaces around operators are not recommended for readability, but allowed in the expression: <br/>
</p>
<pre>A+B
</pre>
<p>More complex expression with a function:</p>

<pre>exp(A+C)+(B-2)*7
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.mapcalc,</i> <i>r3.mapcalc,</i> <i>t.rast.mapcalc,</i> <i>g.region</i> <i></i></p> <h2>AUTHORS</h2>
<p>Vaclav Petras, NCSU GeoForAll Lab <br/> Michael Barton, Arizona State University (updated to GRASS 5.7) <br/> R. Brunzema (original 5.0 Bash version)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.mapcalc.simple source code (history)</p>
<p>Latest change: Thursday Nov 06 16:58:52 2025 in commit: 5bb7b0219668e549efe4d25cadebf58f0d38e957</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
