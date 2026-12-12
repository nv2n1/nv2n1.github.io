---
title: "gluttabletbuttonfunc(3)"
name: "gluttabletbuttonfunc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gluttabletbuttonfunc/"
description: "glutTabletButtonFunc – Sets a tablet button callback."
---

<p><code>glutTabletButtonFunc</code> &#8211; Sets a tablet button callback.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; input</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutTabletButtonFunc void( *callback )( int button int state int x int y )</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;callback Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Client tablet button hook.</p>
<h2>Description</h2>
<p>This function registers a Bf Sy<br/>
&nbsp;callback Ef<br/>
&nbsp;by which you receive reports a tablet button status feature. Buttons are reported with Bf Sy<br/>
&nbsp;button Ef<br/>
&nbsp;in the range 1 to glutDeviceGet( Bf Sy<br/>
&nbsp;GLUT_NUM_TABLET_BUTTONS). Ef<br/>
&nbsp;&nbsp; Bf Sy<br/>
&nbsp;state Ef<br/>
&nbsp;is either Bf Sy<br/>
&nbsp;GLUT_UP Ef<br/>
&nbsp;or&nbsp; Bf Sy<br/>
&nbsp;GLUT_DOWN Ef<br/>
&nbsp;and&nbsp; Bf Sy<br/>
&nbsp;x Ef<br/>
&nbsp;and&nbsp; Bf Sy<br/>
&nbsp;y Ef<br/>
&nbsp;are the tablet coordinate (see glutTabletMotionFunc() for the bounds of Bf Sy<br/>
&nbsp;x Ef<br/>
&nbsp;and&nbsp; Bf Sy<br/>
&nbsp;y). Ef<br/>
&nbsp; </p>
<p> The callback is bound to the Bf Li<br/>
&nbsp;current window Ef<br/>
&nbsp;. </p>
<h2>Caveats</h2>
<p>OpenGLUT does not implement tablet support. </p>
<p> Buttons are Bf Em<br/>
&nbsp;not Ef<br/>
&nbsp;&nbsp;pressure-sensitive. </p>
<h2>Todo</h2>
<p>We might want to add support for this sooner or later. Although a tablet could also be generalized as a mouse. There are relatively cheap AipTek HyperPen tablets, and slightly less cheap Wacom tablets on many store shelves. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-gluttabletbuttonfunc/">glutTabletButtonFunc</a>(3) <a href="/docs/linux/man/3-glutmousefunc/">glutMouseFunc</a>(3)</p>
