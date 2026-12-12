---
title: "glutgetcolor(3)"
name: "glutgetcolor"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutgetcolor/"
description: "glutGetColor – Gets an indexed color-mode entry's Red, Green, or Blue value."
---

<p><code>glutGetColor</code> &#8211; Gets an indexed color-mode entry&#8217;s Red, Green, or Blue value.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; colormap</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft GLfloat Fn glutGetColor int color int component</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;color Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The palette entry to fetch. </p>
<p> Bf Em<br/>
&nbsp;component Ef<br/>
&nbsp;Whether to fetch Red, Green, or Blue.</p>
<h2>Description</h2>
<p>Allows you to get individual color-map entries in a Bf Sy<br/>
&nbsp;GLUT_INDEX Ef<br/>
&nbsp;type of display.&nbsp;&nbsp;Respects the current layer setting. </p>
<p> Bf Sy<br/>
&nbsp;component Ef<br/>
&nbsp;may be any of: </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_RED Ef<br/>
&nbsp;<br/>
&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_GREEN Ef<br/>
&nbsp;<br/>
&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_BLUE Ef<br/>
&nbsp; </p>
<h2>Bugs</h2>
<p>Unimplemented. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutsetcolor/">glutSetColor</a>(3) <a href="/docs/linux/man/3-glutcopycolormap/">glutCopyColorMap</a>(3)</p>
