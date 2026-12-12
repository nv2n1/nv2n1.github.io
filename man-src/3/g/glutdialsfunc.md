---
title: "glutdialsfunc(3)"
name: "glutdialsfunc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutdialsfunc/"
description: "glutDialsFunc – Sets a dials-box button callback."
---

<p><code>glutDialsFunc</code> &#8211; Sets a dials-box button callback.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; input</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutDialsFunc void( *callback )( int dial int value )</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;callback Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Client dials-box dial hook.</p>
<h2>Description</h2>
<p>A dials-and-buttons box has dials numbered from 1 to glutDeviceGet( Bf Sy<br/>
&nbsp;GLUT_NUM_BUTTON_BOX_DIALS), Ef<br/>
&nbsp;inclusive. The parameters to Bf Sy<br/>
&nbsp;callback Ef<br/>
&nbsp;are the&nbsp; Bf Sy<br/>
&nbsp;dial Ef<br/>
&nbsp;and its Bf Sy<br/>
&nbsp;value Ef<br/>
&nbsp;the latter being an absolute rotation in degrees. </p>
<p> The callback is bound to the Bf Li<br/>
&nbsp;current window Ef<br/>
&nbsp;. </p>
<h2>Caveats</h2>
<p>OpenGLUT does not implement dials-box support. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutbuttonboxfunc/">glutButtonBoxFunc</a>(3)</p>
