---
title: "stl_boolean(1)"
name: "stl_boolean"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_boolean/"
description: "stl_boolean – stl_boolean performs CSG operations on two STL files."
---

<p>stl_boolean – stl_boolean performs CSG operations on two STL files.</p> <h2>DESCRIPTION</h2>
<p>stl_boolean performs CSG operations on two STL files.</p>
<p>usage: stl_boolean <b>-a</b> &lt;stl file A&gt; <b>-b</b> &lt;stl file B&gt; [ <b>-i</b> ] [ <b>-u</b> ] [ <b>-d</b> ] &lt;output file&gt;</p>
<dl> 
 
<dd>Performs a mesh CSG boolean operation on STL files A and B using BSP trees.</dd>
</dl>
<p><b>-i</b> - performs the intersection of A and B</p>
<p><b>-u</b> - performs the union of A and B (default)</p>
<p><b>-d</b> - performs 'A minus B', produces the volume present in A but not present in B</p>
