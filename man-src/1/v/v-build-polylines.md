---
title: "v.build.polylines(1)"
name: "v-build-polylines"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-build-polylines/"
description: "v.build.polylines – Builds polylines from lines or boundaries."
---

<p><i></i><b>v.build.polylines</b> - Builds polylines from lines or boundaries.</p> <h2>KEYWORDS</h2>
<p>vector, topology, geometry, line, node, vertex</p> <h2>SYNOPSIS</h2>
<p>v.build.polylines v.build.polylines --help v.build.polylines input=name output=name [cats=string] [type=string[,string,...]] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>cats</b>=<i>string</i></dt> 
<dd>Category number mode <br/> Options: <i>no, first, multi, same</i> <br/> Default: <i>no</i> <br/> <b>no</b>: Do not assign any category number to polyline <br/> <b>first</b>: Assign category number of first line to polyline <br/> <b>multi</b>: Assign multiple category numbers to polyline <br/> <b>same</b>: Create polyline from lines with same categories</dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>line, boundary</i> <br/> Default: <i>line,boundary</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.build.polylines</i> builds polylines from the lines or boundaries in a vector map.</p>
<p>A line is defined by one start node, one end node and any number of vertices between the start and end nodes. The shortest possible line consists of only two vertices where the coordinates of the start and end nodes are identical to those of the two vertices.</p>
<p><i>v.build.polylines</i> picks a line and from its start node, walks back as long as exactly one other line of the same type is connected to this node. Line directions are reversed as required, i.e. it does not matter if the next line is connected to the current node by its start or end node. Once the start line of a polyline is identified, it walks forward and adds all vertices (in reverse order if needed) of connected lines to the start line, i.e. the start line and connecting lines are reversed as needed. That is, if a line is reversed depends on what node is initially picked for building polylines. If the direction of lines is important (it’s not for boundaries to build areas), you have to manually change line directions with either <i>v.edit</i> or the <i>wxGUI vector</i> <i>digitizer</i>.</p>
<p>Polylines provide the most appropriate representation of curved lines when it is important that nodes serve to define topology rather than geometry. Curved lines are usually digitized as polylines, but these are sometimes broken into their constituent straight line segments during conversion from one data format to another. <i>v.build.polylines</i> can be used to rebuild such broken polylines.</p> <h2>NOTES</h2>
<p><i>v.build.polylines</i> combines only lines of the same type to a new polyline, i.e. lines and boundaries are kept separate.</p>
<p>Category number(s) are assigned to a polyline based on <b>cats</b> parameter.</p> <ul> <li><b>cats=no</b> - No category number is assigned to a polyline. Also attributes tables linked to the input vector map are not copied to the output vector map.</li> <li><b>cats=first</b> - Assign to a polyline category number of the first line. All linked attributes tables are copied to the output vector map without filtering, but the categories are processed according to the cats option.</li> <li><b>cats=multi</b> - If the lines that make up a polyline have different category numbers then <i>v.build.polylines</i> will set the multiple category numbers to a polyline. Also all linked attributes tables are copied to the output vector map.</li> <li><b>cats=same</b> - Assigned lines to a polyline have same category numbers in all layers. Linked attributes tables are copied to the output vector map.</li>
</ul><p><i>v.build.polylines</i> correctly handles <b>input</b> vector maps containing lines, boundaries, centroids and points. Lines and boundaries will be converted to polylines. Areas are guaranteed to be preserved.</p><h2>ACKNOWLEDGEMENTS</h2>
<p>This program was originally written during Mark Lake’s tenure of a Leverhulme Special Research Fellowship at University College London.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.build,</i> <i>v.in.ascii,</i> <i>v.edit,</i> <i>v.split</i> <i></i></p> <h2>AUTHORS</h2>
<p>Mark Lake, Institute of Archaeology, University College London. <br/> Major rewrite by Radim Blazek, October 2002 <br/> Category mode added by Martin Landa, FBK-irst, Trento, Italy, October 2007 <br/> Support for categories, attributes, and different line types by Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: v.build.polylines source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
