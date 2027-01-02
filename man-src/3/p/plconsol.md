---
title: "plconsol(3)"
name: "plconsol"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plconsol/"
description: "PLConsol() – polylist consolidator."
---

<p>PLConsol() - polylist consolidator.</p> <h2>SYNOPSIS</h2>
<pre><code>Geom *PLConsol(Geom *g, float prec);</code></pre><h2>DESCRIPTION</h2>
<p>PLConsol() is a function which takes a geom, which must be a polylist, as its argument and returns a version of the polylist which has no repeated vertices. Two vertices are considered to be identical if they are within prec of one another. The comparison takes into account only the location of the points, not their normals or colors.</p>
<p>The vertices of the resultant polyline have been sorted, and so there order bears no resemblance to the order of the point in the original polylist.</p> <h2>LINKING</h2>
<p>PLConsol() is part of the geomutil library; see geomutil(3) for information on how to link your program with this library.</p> <h2>SEE ALSO</h2>
<p>offconsol(1), geomview(1), geomutil(3)</p> <h2>AUTHOR</h2>
<pre>Celeste Fowler
The Geometry Center</pre>
