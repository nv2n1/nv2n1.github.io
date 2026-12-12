---
title: "glutwiretorus(3)"
name: "glutwiretorus"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutwiretorus/"
description: "glutWireTorus – Draw a wireframe torus."
---

<p><code>glutWireTorus</code> &#8211; Draw a wireframe torus.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; geometry</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutWireTorus GLdouble dInnerRadius GLdouble dOuterRadius GLint nSides GLint nRings</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;dInnerRadius Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Radius of&nbsp;&#8220;tube&#8221; </p>
<p> Bf Em<br/>
&nbsp;dOuterRadius Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Radius of&nbsp;&#8220;path&#8221; </p>
<p> Bf Em<br/>
&nbsp;nSides Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Facets around&nbsp;&#8220;tube&#8221; </p>
<p> Bf Em<br/>
&nbsp;nRings Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Joints along&nbsp;&#8220;path&#8221;</p>
<h2>Description</h2>
<p>This function effectively wraps a cylinder with Bf Sy<br/>
&nbsp;nSides Ef<br/>
&nbsp;slats and bends it at Bf Sy<br/>
&nbsp;nRings Ef<br/>
&nbsp;facets around a circular path, forming a torus, or &#8220;donut&#8221;. The center is at the origin and the &#8220;path&#8221; rings around the z axis. </p>
<p> The torus parameters can be explored interactively with the OpenGLUT shapes demo. </p>
<h2>Caveats</h2>
<p>Bf Sy<br/>
&nbsp;dInnerRadius Ef<br/>
&nbsp;and&nbsp; Bf Sy<br/>
&nbsp;dOuterRadius Ef<br/>
&nbsp;are&nbsp; Bf Em<br/>
&nbsp;not Ef<br/>
&nbsp;&nbsp;analogous to similar measurements of an anulus. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutsolidtorus/">glutSolidTorus</a>(3)</p>
