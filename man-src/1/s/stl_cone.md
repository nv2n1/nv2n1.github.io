---
title: "stl_cone(1)"
name: "stl_cone"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_cone/"
description: "stl_cone – stl_cone outputs an STL file of a single cone."
---

<p>stl_cone – stl_cone outputs an STL file of a single cone.</p> <h2>DESCRIPTION</h2>
<p>stl_cone outputs an STL file of a single cone.</p>
<p>usage: stl_cone [ <b>-r</b> &lt;radius&gt; ] [ <b>-t</b> &lt;top radius&gt; ] [ <b>-h</b> &lt;height&gt; ] [ <b>-s</b> &lt;segments&gt; ] [ &lt;output file&gt; ]</p>
<dl> 
 
<dd>Outputs an stl file of a cone with the provided radius, top radius, height and number of segments to approximate a circle. If the radius or height are omitted, they default to 1. The top radius defaults to 0. If top radius is greater than 0, will output a truncated code. If segments is omitted, it defaults to 32. If no output file is provided, data is sent to stdout.</dd>
</dl>
