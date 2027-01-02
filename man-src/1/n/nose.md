---
title: "nose(1)"
name: "nose"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nose/"
description: "nose – test geomview's picking facility"
---

<p>nose – test geomview's picking facility</p> <h2>DESCRIPTION</h2>
<p>Nose is a geomview module which tests the geomview picking facility.</p>
<p>Nose has no panel of its own. You invoke it by selecting the &quot;Nose&quot; line in the APPLICATIONS browser. Once invoked, nose waits for you to click the right mouse button with the cursor over some object in a geomview camera window. It then draws a little box on the spot where you clicked. If the picked spot is along an edge, it also draws a pair of boxes at the endpoints of the edge, and a line segment along the edge. If the picked spot is on a vertex, the box is a different color.</p>
<p>Nose is not necessarily intended to be a useful program. It is just a simple example of how an external program can find out about and make use of geomview pick events.</p>
 <h2>SEE ALSO</h2>
<p>geomview(1)</p> <h2>AUTHOR</h2>
<pre>Mark Phillips
Geometry Center</pre>
