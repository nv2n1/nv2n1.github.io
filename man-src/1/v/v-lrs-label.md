---
title: "v.lrs.label(1)"
name: "v-lrs-label"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-lrs-label/"
description: "v.lrs.label – Creates stationing from input lines, and linear reference system."
---

<p><i></i><b>v.lrs.label</b> - Creates stationing from input lines, and linear reference system.</p> <h2>KEYWORDS</h2>
<p>vector, linear reference system, network</p> <h2>SYNOPSIS</h2>
<p>v.lrs.label v.lrs.label --help v.lrs.label input=name output=name [llayer=string] [rsdriver=string] [rsdatabase=string] rstable=string [labels=string] [offset=string[,string,...]] [xoffset=float] [yoffset=float] [reference=string] [font=string] [size=integer] [color=name] [width=integer] [highlight_color=name] [highlight_width=integer] [bgcolor=name] [border=name] [opaque=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input vector map <br/> Input vector map containing lines</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output vector map where stationing will be written</dd> 
<dt><b>llayer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Line layer <br/> Default: <i>1</i></dd> 
<dt><b>rsdriver</b>=<i>string</i></dt> 
<dd>Driver name for reference system table <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>rsdatabase</b>=<i>string</i></dt> 
<dd>Database name for reference system table <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>rstable</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of the reference system table</dd> 
<dt><b>labels</b>=<i>string</i></dt> 
<dd>Label file</dd> 
<dt><b>offset</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>PM left, MP right, stationing left, stationing right offset <br/> Default: <i>50,100,25,25</i></dd> 
<dt><b>xoffset</b>=<i>float</i></dt> 
<dd>Offset label in label x-direction in map units <br/> Default: <i>25</i></dd> 
<dt><b>yoffset</b>=<i>float</i></dt> 
<dd>Offset label in label y-direction in map units <br/> Default: <i>5</i></dd> 
<dt><b>reference</b>=<i>string</i></dt> 
<dd>Reference position <br/> Options: <i>center, left, right, upper, lower</i> <br/> Default: <i>center</i></dd> 
<dt><b>font</b>=<i>string</i></dt> 
<dd>Font <br/> Default: <i>standard</i></dd> 
<dt><b>size</b>=<i>integer</i></dt> 
<dd>Label size (in map-units) <br/> Options: <i>1-1000</i> <br/> Default: <i>100</i></dd> 
<dt><b>color</b>=<i>name</i></dt> 
<dd>Text color <br/> Either a standard color name or R:G:B triplet <br/> Default: <i>black</i></dd> 
<dt><b>width</b>=<i>integer</i></dt> 
<dd>Line width of text <br/> Only for d.label output <br/> Options: <i>1-100</i> <br/> Default: <i>1</i></dd> 
<dt><b>highlight_color</b>=<i>name</i></dt> 
<dd>Highlight color for text <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>none</i></dd> 
<dt><b>highlight_width</b>=<i>integer</i></dt> 
<dd>Line width of highlight color <br/> Only for d.label output <br/> Options: <i>0-100</i> <br/> Default: <i>0</i></dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Background color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>none</i></dd> 
<dt><b>border</b>=<i>name</i></dt> 
<dd>Border color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>none</i></dd> 
<dt><b>opaque</b>=<i>string</i></dt> 
<dd>Opaque to vector <br/> Only relevant if background color is selected <br/> Options: <i>yes, no</i> <br/> Default: <i>yes</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.lrs.label</i> generates LRS labels for pretty-printing of a LRS. This example is written for the Spearfish dataset (it continues the example from <i>v.lrs.create</i>).</p>

<pre>v.lrs.label route_lrs rstable=route_lrs output=route_lrs_labels \
            labels=labels col=red size=50 xoffset=100
g.region vector=route_lrs n=n+100 s=s-100 -p
d.erase
d.vect route_lrs
d.vect route_lrs_labels col=grey type=line
d.vect busstops disp=attr attr=cat size=10 bg=white lcol=green yref=bottom
d.vect busstops icon=basic/circle fcol=green
d.labels labels
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.lrs.create,</i> <i>v.lrs.segment,</i> <i>v.lrs.where,</i> <i>d.labels,</i> <i>v.label</i> <i></i></p>
<p><i></i> <i>LRS tutorial,</i> <br/> Introducing the Linear Reference System in GRASS </p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-irst/MPA Solutions <br/> Documentation update (based on above journal article and available fragments): Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: v.lrs.label source code (history)</p>
<p>Latest change: Friday May 09 14:33:40 2025 in commit: b356c7e108fcbeca77474c8e83ebec8f1e7b3e4a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
