---
title: "cgalsimp2(7)"
name: "cgalsimp2"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cgalsimp2/"
description: "cgalsimp2 – triangular surface mesh simplification"
---

<p>cgalsimp2 – triangular surface mesh simplification</p> <h2>SYNOPSIS</h2>
<pre><code>cgalsimp2 input.off keepratio</code></pre><h2>DESCRIPTION</h2>
<p>The cgalsimp2 utility is a surface mesh simplification utility built on the CGAL library (http://cgal.org). This tool utilizes the Lindstrom–Turk algorithm and decimate a surface mesh into a coarser downsampled surface. The output mesh is stored in a file named &quot;out.off&quot;.</p>
<p>Please see https://doc.cgal.org/latest/Surface_mesh_simplification/ for details regarding the underlying algorithm.</p> <h2>OPTIONS</h2>
<p>This program accepts the following input parameters:</p>
<dl> 
<dt><b>input.off</b>|(required)</dt> 
<dd>The input surface mesh in the OFF format</dd> 
<dt><b>keepratio</b>|(required)</dt> 
<dd>A 0-1 floating point number denoting the percentage of edges that will be preserved (1-keepratio is the percentage of edges that will be decimated. If keepratio is negative, it triggers the &quot;LindstromTurk placement&quot; policy; otherwise, it uses a mid-point placement policy by clapsing an edge to its mid-point.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cgalmesh(7), cgalsurf(7), cgalpoly(7), cork(7), meshfix(7), jmeshlib(7)</p> <h2>AUTHOR</h2>
<p>Qianqian Fang (fangqq@gmail.com), Fernando Cacciola and Andreas Fabri</p>
