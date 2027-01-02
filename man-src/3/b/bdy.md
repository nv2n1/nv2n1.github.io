---
title: "bdy(3)"
name: "bdy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bdy/"
description: "bdy – boundary curve finder"
---

<p>bdy - boundary curve finder</p> <h2>SYNOPSIS</h2>
<pre><code>#include "bdy.h"
Geom *Bdy(Geom *, float prec);</code></pre><h2>DESCRIPTION</h2>
<p>Bdy() is a function which takes a geom as its argument. The geom is then converted to a polylist, which is compressed (See plconsol(3). Bdy() then counts the number of edges in the polylist used once and only once, and returns a vector object containing these edges. The precision, prec, is used to determine the maximum distance between vertices which may be considered identical. If the vertices must have identical coordinates, this value should be set to 0.0. It is generally desirable to set the value somewhat higher to allow for round-off error.</p>
<p>The vector object is always black.</p> <h2>BUGS</h2>
<p>The vector object is not a particularly compact representation of itself, since it contains many 2-vertex segments which could be combined into a longer polyline.</p> <h2>LINKING</h2>
<p>Bdy() is part of the geomutil library; see geomutil(3) for information on how to link your program with this library.</p> <h2>SEE ALSO</h2>
<p>bdy(1), geomview(1), anytopl(3), geomutil(3)</p> <h2>AUTHOR</h2>
<pre>Celeste Fowler
The Geometry Center</pre>
