---
title: "stl_decimate(1)"
name: "stl_decimate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_decimate/"
description: "stl_decimate – stl_decimate simplifies the provided STL file using Sven Forstmann's implementation of Fast Quadric Mesh Simplification: https://github.com/sp4cerat/Fast-Quadric-Mesh-Simplification"
---

<p>stl_decimate – stl_decimate simplifies the provided STL file using Sven Forstmann's implementation of Fast Quadric Mesh Simplification: https://github.com/sp4cerat/Fast-Quadric-Mesh-Simplification</p> <h2>DESCRIPTION</h2>
<p>stl_decimate simplifies the provided STL file using Sven Forstmann's implementation of Fast Quadric Mesh Simplification: https://github.com/sp4cerat/Fast-Quadric-Mesh-Simplification</p>
<p>usage: stl_decimate [ <b>-t</b> &lt;target triangle count&gt; ] [ <b>-p</b> &lt;percentage of triangles to keep&gt; ] &lt;input file&gt; &lt;output file&gt;</p>
<dl> 
 
<dd>Outputs a simplified version of the input mesh. <b>-t</b> is used to specifiy an exact triangle count (an integer). <b>-p</b> is used to specifiy a fraction of the starting triangle count (a floating point number between 0 and 1). If both <b>-t</b> and <b>-p</b> are used, the smaller number of triangles is used. If neither are provided, <b>-p</b> defaults to .5.</dd>
</dl>
