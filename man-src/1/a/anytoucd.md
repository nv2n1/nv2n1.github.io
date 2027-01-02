---
title: "anytoucd(1)"
name: "anytoucd"
section: "1"
letter: "a"
url: "/docs/linux/man/1-anytoucd/"
description: "anytoucd – filter to convert a geomview data file into a data file in the so-called 'ucd' (Unstructured Cell Data) format."
---

<p>anytoucd – filter to convert a geomview data file into a data file in the so-called 'ucd' (Unstructured Cell Data) format.</p> <h2>SYNOPSIS</h2>
<pre><code>anytoucd</code></pre><h2>DESCRIPTION</h2>
<p>Anytoucd reads a geom from standard in and outputs the equivalent ucd stream to standard out.</p>
<p>Anytoucd calls anytopl(1) before converting to ucd.</p>
<p>Full documentation for ucd format is available from AVS documentation in an appendix in the Developer's Guide.</p> <h2>BUGS</h2>
<p>Currently no support for vectors.</p>
<p>4D OOGL objects are not treated correctly currently.</p> <h2>SEE ALSO</h2>
<p>anytopl(3), ucdtooff(1)</p> <h2>AUTHOR</h2>
<pre>Charlie Gunn
The Geometry Center</pre>
