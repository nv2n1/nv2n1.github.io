---
title: "gluttabletmotionfunc(3)"
name: "gluttabletmotionfunc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gluttabletmotionfunc/"
description: "glutTabletMotionFunc – Sets a tablet motion callback."
---

<p><code>glutTabletMotionFunc</code> &#8211; Sets a tablet motion callback.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; input</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutTabletMotionFunc void (* callback)( int x int y )</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;callback Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Client tablet motion hook.</p>
<h2>Description</h2>
<p>This function registers a Bf Sy<br/>
&nbsp;callback Ef<br/>
&nbsp;by which OpenGLUT reports a puck or stylus position in the range of [0, 2000] along the Bf Sy<br/>
&nbsp;x Ef<br/>
&nbsp;and&nbsp; Bf Sy<br/>
&nbsp;y Ef<br/>
&nbsp;axes. </p>
<p> The callback is bound to the Bf Li<br/>
&nbsp;current window Ef<br/>
&nbsp;. </p>
<h2>Caveats</h2>
<p>OpenGLUT does not implement tablet support. </p>
<p> This API does not include tilt information. </p>
<h2>Todo</h2>
<p>We might want to add support for this sooner or later. Although a tablet could also be generalized as a mouse. There are relatively cheap AipTek HyperPen tablets, and slightly less cheap Wacom tablets on many store shelves. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-gluttabletbuttonfunc/">glutTabletButtonFunc</a>(3) <a href="/docs/linux/man/3-glutmousefunc/">glutMouseFunc</a>(3)</p>
