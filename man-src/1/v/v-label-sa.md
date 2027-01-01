---
title: "v.label.sa(1)"
name: "v-label-sa"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-label-sa/"
description: "v.label.sa – Create optimally placed labels for vector map(s)"
---

<p><i></i><b>v.label.sa</b> - Create optimally placed labels for vector map(s)</p> <h2>KEYWORDS</h2>
<p>vector, paint labels</p> <h2>SYNOPSIS</h2>
<p>v.label.sa v.label.sa --help v.label.sa map=name [type=string[,string,...]] [layer=string] column=string labels=name font=string [size=float] [isize=float] [charset=string] [color=string] [hcolor=string] [hwidth=float] [background=string] [opaque=yes|no] [border=string] [width=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, area</i> <br/> Default: <i>point,line,area</i></dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>column</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of attribute column to be used for labels</dd> 
<dt><b>labels</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for new paint-label file</dd> 
<dt><b>font</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of TrueType font (as listed in the fontcap)</dd> 
<dt><b>size</b>=<i>float</i></dt> 
<dd>Label size (in map-units) <br/> Default: <i>100</i></dd> 
<dt><b>isize</b>=<i>float</i></dt> 
<dd>Icon size of point features (in map-units) <br/> Default: <i>10</i></dd> 
<dt><b>charset</b>=<i>string</i></dt> 
<dd>Character encoding (default: UTF-8) <br/> Default: <i>UTF-8</i></dd> 
<dt><b>color</b>=<i>string</i></dt> 
<dd>Text color <br/> Options: <i>aqua, black, blue, brown, cyan, gray, green, grey, indigo, magenta, orange, purple, red, violet, white, yellow</i> <br/> Default: <i>black</i></dd> 
<dt><b>hcolor</b>=<i>string</i></dt> 
<dd>Highlight color for text <br/> Options: <i>none, aqua, black, blue, brown, cyan, gray, green, grey, indigo, magenta, orange, purple, red, violet, white, yellow</i> <br/> Default: <i>none</i></dd> 
<dt><b>hwidth</b>=<i>float</i></dt> 
<dd>Width of highlight coloring <br/> Default: <i>0</i></dd> 
<dt><b>background</b>=<i>string</i></dt> 
<dd>Background color <br/> Options: <i>none, aqua, black, blue, brown, cyan, gray, green, grey, indigo, magenta, orange, purple, red, violet, white, yellow</i> <br/> Default: <i>none</i></dd> 
<dt><b>opaque</b>=<i>yes|no</i></dt> 
<dd>Opaque to vector (only relevant if background color is selected) <br/> Options: <i>yes, no</i> <br/> Default: <i>yes</i></dd> 
<dt><b>border</b>=<i>string</i></dt> 
<dd>Border color <br/> Options: <i>none, aqua, black, blue, brown, cyan, gray, green, grey, indigo, magenta, orange, purple, red, violet, white, yellow</i> <br/> Default: <i>none</i></dd> 
<dt><b>width</b>=<i>float</i></dt> 
<dd>Border width (only for ps.map output) <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.label.sa</i> makes a label-file from a GRASS vector map with labels created from attributes in the attached table. The labels are placed in as optimal place as possible. The label file has the same syntax as the one created by v.label</p> <h2>EXAMPLE</h2>
<p>North Carolina example:</p>

<pre># get font names:
d.font -L
v.label.sa roadsmajor labels=roads_labels column=ROAD_NAME color=red \
           background=white size=250 font=Vera
# set region:
g.region raster=lsat7_2002_10 -p
# display:
d.rgb b=lsat7_2002_10 g=lsat7_2002_20 r=lsat7_2002_30
d.vect roadsmajor col=yellow
d.labels roads_labels
</pre>
<p><i>Road labeling with v.label.sa (Raleigh, North Carolina, USA, area)</i></p> <h2>REFERENCES</h2>
<p>Edmondson, Christensen, Marks and Shieber: A General Cartographic Labeling Algorithm, Cartographica, Vol. 33, No. 4, Winter 1996, pp. 13-23 The algorithm works by the principle of Simulated Annealing.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.label</i> <br/> d.labels <br/> ps.map Wikipedia article on simulated annealing </p> <h2>AUTHOR</h2>
<p>Wolf Bergenheim</p> <h2>SOURCE CODE</h2>
<p>Available at: v.label.sa source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
