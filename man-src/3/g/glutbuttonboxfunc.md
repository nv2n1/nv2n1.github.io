---
title: "glutbuttonboxfunc(3)"
name: "glutbuttonboxfunc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutbuttonboxfunc/"
description: "glutButtonBoxFunc – Sets a button-box button callback."
---

<p><code>glutButtonBoxFunc</code> &#8211; Sets a button-box button callback.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; input</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutButtonBoxFunc void( *callback )( int button int state )</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;callback Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Client buttonbox button hook.</p>
<h2>Description</h2>
<p>A dials-and-buttons box has buttons numbered from 1 to glutDeviceGet( Bf Sy<br/>
&nbsp;GLUT_NUM_BUTTON_BOX_BUTTONS), Ef<br/>
&nbsp;inclusive. The parameters callback are the Bf Sy<br/>
&nbsp;button Ef<br/>
&nbsp;and its Bf Sy<br/>
&nbsp;state Ef<br/>
&nbsp;as either&nbsp; Bf Sy<br/>
&nbsp;GLUT_UP Ef<br/>
&nbsp;or&nbsp; Bf Sy<br/>
&nbsp;GLUT_DOWN Ef<br/>
&nbsp;. </p>
<p> The callback is bound to the Bf Li<br/>
&nbsp;current window Ef<br/>
&nbsp;. </p>
<h2>Caveats</h2>
<p>OpenGLUT does not implement button-box support. </p>
<p> Also in contrast, mouse buttons are numbered from 0 in the GLUT API. This is a wrinkle. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutdialsfunc/">glutDialsFunc</a>(3)</p>
