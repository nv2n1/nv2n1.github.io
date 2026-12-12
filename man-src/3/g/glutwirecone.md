---
title: "glutwirecone(3)"
name: "glutwirecone"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutwirecone/"
description: "glutWireCone – Draw a wireframe cone."
---

<p><code>glutWireCone</code> &#8211; Draw a wireframe cone.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; geometry</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutWireCone GLdouble base GLdouble height GLint slices GLint stacks</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;base Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Cone radius at the base in the xy plane. </p>
<p> Bf Em<br/>
&nbsp;height Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Height of cone in positive z direction. </p>
<p> Bf Em<br/>
&nbsp;slices Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The number of divisions around the z axis.&nbsp;(latitudal) </p>
<p> Bf Em<br/>
&nbsp;stacks Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The number of divisions along the z axis.&nbsp;(longitudal)</p>
<h2>Description</h2>
<p>The glutWireCone() function draws a wireframe cone with a base in the xy plane oriented in positive z. </p>
<h2>Caveats</h2>
<p>The number of line segments representing the conical surface is proportional to (slices*stacks). </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutsolidcone/">glutSolidCone</a>(3)</p>
