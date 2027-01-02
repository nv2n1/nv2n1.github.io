---
title: "math2oogl(1)"
name: "math2oogl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-math2oogl/"
description: "math2oogl – convert Mathematica grphics object to OOGL format"
---

<p>math2oogl – convert Mathematica grphics object to OOGL format</p> <h2>SYNOPSIS</h2>
<pre><code>math2oogl
math2oogl -togeomview objectname geomview-path</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>math2oogl</b> command.</p>
<p><b>math2oogl</b> converts Mathematica graphics objects, read from standard input, to OOGL format, written to standard output. SurfaceGraphics and MeshGraphics objects are converted to an OOGL MESH; a Graphics3D object is converted to OFF; and a BezierPatch is converted to a BEZuvn.</p>
<p>Note that we expect the graphics objects to have been processed as in OOGL.m, i.e. provide dimension and meshrange information and print out the colors before the points for SurfaceGraphics objects, and convert the characters &quot;(){}, &quot; to a newline.</p> <h2>FILES</h2>
<p><i>/usr/share/geomview/mathematica/OOGL.m</i></p> <h2>SEE ALSO</h2>
<p><b>geomview</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Steve Robbins &lt;steven.robbins@videotron.ca&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
