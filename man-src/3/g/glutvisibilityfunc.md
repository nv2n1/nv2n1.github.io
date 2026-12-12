---
title: "glutvisibilityfunc(3)"
name: "glutvisibilityfunc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutvisibilityfunc/"
description: "glutVisibilityFunc – Sets the Visibility callback for the current window."
---

<p><code>glutVisibilityFunc</code> &#8211; Sets the Visibility callback for the current window.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; deprecated</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutVisibilityFunc void( *callback )( int status )</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;callback Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Client hook for visibility changes.</p>
<h2>Description</h2>
<p>OpenGLUT may call this function when your window&#8217;s visbility status has changed. Bf Sy<br/>
&nbsp;status Ef<br/>
&nbsp;can take on two values: Bf Sy<br/>
&nbsp;GLUT_NOT_VISIBLE Ef<br/>
&nbsp;or&nbsp; Bf Sy<br/>
&nbsp;GLUT_VISIBLE Ef<br/>
&nbsp;. If any pixel of your window (including descendants) is visible, your window is Bf Sy<br/>
&nbsp;GLUT_VISIBLE Ef<br/>
&nbsp;. </p>
<p> The callback is bound to the Bf Li<br/>
&nbsp;current window Ef<br/>
&nbsp;. </p>
<h2>Caveats</h2>
<p>This is not a polling mechanism. You are only informed of transitions that OpenGLUT observes while your callback is in place. </p>
<p> This function appears to be superceded by glutWindowStatusFunc(). </p>
<p> This callback is mutually exclusive of glutWindowStatusFunc(). </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutwindowstatusfunc/">glutWindowStatusFunc</a>(3)</p>
