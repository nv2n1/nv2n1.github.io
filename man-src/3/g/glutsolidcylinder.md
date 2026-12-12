---
title: "glutsolidcylinder(3)"
name: "glutsolidcylinder"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutsolidcylinder/"
description: "glutSolidCylinder – Draw a solid cylinder."
---

<p><code>glutSolidCylinder</code> &#8211; Draw a solid cylinder.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; geometry</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutSolidCylinder GLdouble radius GLdouble height GLint slices GLint stacks</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;radius Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Radius of the cylinder. </p>
<p> Bf Em<br/>
&nbsp;height Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Z height. </p>
<p> Bf Em<br/>
&nbsp;slices Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Divisions around z axis. </p>
<p> Bf Em<br/>
&nbsp;stacks Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Divisions along z axis.</p>
<h2>Description</h2>
<p>glutSolidCylinder() draws a shaded cylinder, the center of whose base is at the origin and whose axis is along the positive z axis. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutwirecylinder/">glutWireCylinder</a>(3)</p>
