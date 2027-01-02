---
title: "jmeshlib(7)"
name: "jmeshlib"
section: "7"
letter: "j"
url: "/docs/linux/man/7-jmeshlib/"
description: "jmeshlib – triangular surface mesh cleaning and repairing"
---

<p>jmeshlib – triangular surface mesh cleaning and repairing</p> <h2>SYNOPSIS</h2>
<pre><code>jmeshlib input.off output.off</code></pre><h2>DESCRIPTION</h2>
<p>The jmeshlib utility is a surface mesh repairing and cleaning utility written by Marco Attene (http://jmeshlib.sourceforge.net/). JMeshLib removes non-manifold vertices in a surface mesh and re-orient the triangles in a consistent node order.</p>
<p>This program accepts the following input parameters:</p>
<dl> 
<dt><b>input.off</b>|(required)</dt> 
<dd>The input surface mesh in the OFF format</dd> 
<dt><b>output.off</b>|(required)</dt> 
<dd>The cleaned surface mesh are saved as output.off</dd>
</dl> <h2>SEE ALSO</h2>
<p>cgalmesh(7), cgalsurf(7), cgalsimp2(7), cgalpoly(7), cork(7), meshfix(7)</p> <h2>AUTHOR</h2>
<p>Marco Attene (attene@ge.imati.cnr.it)</p>
