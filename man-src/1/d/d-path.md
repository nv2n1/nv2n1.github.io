---
title: "d.path(1)"
name: "d-path"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-path/"
description: "d.path – Finds shortest path for selected starting and ending node."
---

<p><i></i><b>d.path</b> - Finds shortest path for selected starting and ending node.</p> <h2>KEYWORDS</h2>
<p>display, network, shortest path</p> <h2>SYNOPSIS</h2>
<p>d.path d.path --help d.path [-gb] map=name [arc_type=string[,string,...]] coordinates=x1,y1,x2,y2 [arc_layer=string] [node_layer=string] [arc_column=string] [arc_backward_column=string] [node_column=string] [highlight_color=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Use geodesic calculation for longitude-latitude locations</dd> 
<dt><b>-b</b></dt> 
<dd>Render bold lines</dd> 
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
<dt><b>arc_type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Arc type <br/> Options: <i>line, boundary</i> <br/> Default: <i>line,boundary</i></dd> 
<dt><b>coordinates</b>=<i>x1,y1,x2,y2</i> <b>[required]</b></dt> 
<dd>Starting and ending coordinates</dd> 
<dt><b>arc_layer</b>=<i>string</i></dt> 
<dd>Arc layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>node_layer</b>=<i>string</i></dt> 
<dd>Node layer <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>2</i></dd> 
<dt><b>arc_column</b>=<i>string</i></dt> 
<dd>Arc forward/both direction(s) cost column (number)</dd> 
<dt><b>arc_backward_column</b>=<i>string</i></dt> 
<dd>Arc backward direction cost column (number)</dd> 
<dt><b>node_column</b>=<i>string</i></dt> 
<dd>Node cost column</dd> 
<dt><b>highlight_color</b>=<i>string</i></dt> 
<dd>Highlight color <br/> Default: <i>red</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.path</i> enables shortest path vector networking. Costs may be either line lengths, or attributes saved in a database table. Supported are cost assignments for both arcs and nodes, and also different in both directions of a vector line. For areas cost will be calculated along boundary lines.</p> <h2>NOTE</h2>
<p>The user needs to display a vector map before using d.path. If no graphics monitor is open, a file map.png is generated in the current directory.</p>
<p>The ’from’ and ’to’ points are entered by mouse into the map displayed in the GRASS monitor, or if the <b>coordinates</b> option is used they can be specified non-interactively. The actions bound to the mouse buttons are described in the terminal window when running the command.</p>
<p>To calculate shortest path non-interactively and save the path to a new vector map, use the <i>v.net.path</i> module.</p> <h2>EXAMPLES</h2>
<p>Interactive shortest path routing on road network (North Carolina sample dataset): <br/>
</p>
<pre>g.region vector=roadsmajor -p
d.vect roadsmajor
d.path roadsmajor coordinates=668646.15,224447.16,668348.83,235894.02
</pre>
<p>Non-interactive shortest path routing on road network (North Carolina sample dataset): <br/>
</p>
<pre>d.path -b roadsmajor coordinates=668646.15,224447.16,668348.83,235894.02
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.net.path</i> <i></i></p> <h2>AUTHOR</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: d.path source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
