---
title: "stl_convex(1)"
name: "stl_convex"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_convex/"
description: "stl_convex – stl_convex prints whether an STL file is a convex polyhedron."
---

<p>stl_convex – stl_convex prints whether an STL file is a convex polyhedron.</p> <h2>DESCRIPTION</h2>
<p>stl_convex prints whether an STL file is a convex polyhedron.</p>
<p>usage: stl_convex [ <b>-v</b> ] [ &lt;input file&gt; ]</p>
<dl> 
 
<dd>Prints whether the input file is a convex polyhedron. If no input file is specified, data is read from stdin. If <b>-v</b> is specified, prints out the Euler characteristic in addition to whether the mesh is convex.</dd>
</dl>
<p>The Euler characteristic of a polyhedral surface is defined as V - E + F, where V is the number of vertices, E is the number of edges, and F is the number of faces. All convex polyhedra will have an Euler characteristic of 2.</p>
