---
title: "stl_cylinder(1)"
name: "stl_cylinder"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_cylinder/"
description: "stl_cylinder – stl_cylinder outputs an STL file of a single cylinder."
---

<p>stl_cylinder – stl_cylinder outputs an STL file of a single cylinder.</p> <h2>DESCRIPTION</h2>
<p>stl_cylinder outputs an STL file of a single cylinder.</p>
<p>usage: stl_cylinder [ <b>-r</b> &lt;radius&gt; ] [ <b>-h</b> &lt;height&gt; ] [ <b>-s</b> &lt;segments&gt; ] [ &lt;output file&gt; ]</p>
<dl> 
 
<dd>Outputs an stl file of a cylinder with the provided radius, height and number of segments to approximate a circle. If the radius or height are omitted, they default to 1. If segments is omitted, it defaults to 32. If no output file is provided, data is sent to stdout.</dd>
</dl>
