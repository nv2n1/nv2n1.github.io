---
title: "glutsetcolor(3)"
name: "glutsetcolor"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutsetcolor/"
description: "glutSetColor – Sets an indexed color-mode entry."
---

<p><code>glutSetColor</code> &#8211; Sets an indexed color-mode entry.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; colormap</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutSetColor int nColor GLfloat red GLfloat green GLfloat blue</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;nColor Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;The palette entry to change. </p>
<p> Bf Em<br/>
&nbsp;red Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;New red value for palette entry. </p>
<p> Bf Em<br/>
&nbsp;green Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;New green value for palette entry. </p>
<p> Bf Em<br/>
&nbsp;blue Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;New blue value for palette entry.</p>
<h2>Description</h2>
<p>glutSetCursor() allows you to set individual color-map entries in a Bf Sy<br/>
&nbsp;GLUT_INDEX Ef<br/>
&nbsp;type of display.&nbsp;&nbsp;Respects the current overlay setting. </p>
<h2>Bugs</h2>
<p>Unimplemented. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutgetcolor/">glutGetColor</a>(3) <a href="/docs/linux/man/3-glutcopycolormap/">glutCopyColorMap</a>(3)</p>
