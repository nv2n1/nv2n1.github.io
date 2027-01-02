---
title: "offconsol(1)"
name: "offconsol"
section: "1"
letter: "o"
url: "/docs/linux/man/1-offconsol/"
description: "offconsol – polylist consolidator."
---

<p>offconsol - polylist consolidator.</p> <h2>SYNOPSIS</h2>
<pre><code>offconsol [precision]</code></pre><h2>DESCRIPTION</h2>
<p>offconsol reads an OFF file from standard input and writes an OFF file in which vertices closer than a given precision have been combined. The default precision is zero. Color and normal information are not taken into account when comparing vertices.</p>
<p>The vertices of the resultant polyline have been sorted, and so there order bears no resemblance to the order of the point in the original polylist.</p> <h2>SEE ALSO</h2>
<p>plconsol(3), geomview(1)</p> <h2>AUTHOR</h2>
<pre>Celeste Fowler
The Geometry Center</pre>
