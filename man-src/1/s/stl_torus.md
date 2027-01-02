---
title: "stl_torus(1)"
name: "stl_torus"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_torus/"
description: "stl_torus – stl_torus outputs an STL file of a single torus."
---

<p>stl_torus – stl_torus outputs an STL file of a single torus.</p> <h2>DESCRIPTION</h2>
<p>stl_torus outputs an STL file of a single torus.</p>
<p>usage: stl_torus [ <b>-o</b> &lt;outer radius&gt; ] [ <b>-i</b> &lt;inner radius&gt; ] [ <b>-s</b> &lt;segments&gt; ] [ <b>-c</b> &lt;cross sectional segments&gt; ] [ &lt;output file&gt; ]</p>
<dl> 
 
<dd>Outputs an stl file of a torus with the provided outer radius, inner radius and number of segments. If the inner radius is omitted, it defaults to .5. If the outer radius is omitted, it defaults to 1. If segments is omitted, it defaults to 32. If cross sectional segments is omitted, it defaults to half the segments. If no output file is provided, data is sent to stdout.</dd>
</dl>
