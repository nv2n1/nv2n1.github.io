---
title: "stl_borders(1)"
name: "stl_borders"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_borders/"
description: "stl_borders – stl_borders prints how many border edges there are in a given STL file."
---

<p>stl_borders – stl_borders prints how many border edges there are in a given STL file.</p> <h2>DESCRIPTION</h2>
<p>stl_borders prints how many border edges there are in a given STL file.</p>
<p>usage: stl_borders [ <b>-e</b> ] [ <b>-i</b> ] [ &lt;input file&gt; ]</p>
<dl> 
 
<dd>Prints how many border edges there are. For a watertight, manifold model, it will be 0. <b>-e</b> - will use the vertices exactly as stored rather than consolidating vertices that are very close together <b>-i</b> - ignore degenerate triangles (those with area very near or exactly 0).</dd>
</dl>
