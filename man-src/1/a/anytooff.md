---
title: "anytooff(1)"
name: "anytooff"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anytooff/"
description: "anytooff – filter to convert a (set of) geomview data file(s) containing any geomview primitives into a single polylist."
---

<p>anytooff – filter to convert a (set of) geomview data file(s) containing any geomview primitives into a single polylist.</p> <h2>SYNOPSIS</h2>
<pre><code>anytooff [filename ...]</code></pre><h2>DESCRIPTION</h2>
<p>Anytooff reads OOGL geometry data (from the given files, if any, otherwise from standard input) and outputs the new polylist (in OFF format) to standard output. Offcombine is a synonym for anytooff.</p> <h2>BUGS</h2>
<p>In converting a list object, anytooff uses PLCombine(3) to merge the members of the list. PLCombine(3) has certain limitations with regard to the way in handles color and normal data; see its manual page for details.</p>
<p>When vector objects are switched into polylists, they are transformed into polygons with two vertices. The faces of the polygons are the same color as the given vectors, but the edges of the polygons, which are their only visible aspect, have no color.</p> <h2>SEE ALSO</h2>
<p>anytopl(3), geomview(1)</p> <h2>AUTHOR</h2>
<pre>Celeste Fowler
The Geometry Center</pre>
