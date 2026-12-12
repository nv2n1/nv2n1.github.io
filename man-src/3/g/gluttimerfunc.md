---
title: "gluttimerfunc(3)"
name: "gluttimerfunc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gluttimerfunc/"
description: "glutTimerFunc – Sets the Timer callback for the current window."
---

<p><code>glutTimerFunc</code> &#8211; Sets the Timer callback for the current window.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; idletimer</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutTimerFunc unsigned int msec void( *callback )( int data ) int data</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;msec Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Milliseconds till invocation. </p>
<p> Bf Em<br/>
&nbsp;callback Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Client function for timer event. </p>
<p> Bf Em<br/>
&nbsp;data Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Arbitrary data;&nbsp;passed to&nbsp; Bf Sy<br/>
&nbsp;callback Ef<br/>
&nbsp;.</p>
<h2>Description</h2>
<p>After Bf Em<br/>
&nbsp;at least Ef<br/>
&nbsp;&nbsp; Bf Sy<br/>
&nbsp;msec Ef<br/>
&nbsp;milliseconds, OpenGLUT will call Bf Sy<br/>
&nbsp;callback Ef<br/>
&nbsp;, passing in your user-supplied Bf Sy<br/>
&nbsp;data Ef<br/>
&nbsp;parameter.&nbsp;&nbsp;OpenGLUT will call your function only once. </p>
<p> This callback is Bf Em<br/>
&nbsp;not Ef<br/>
&nbsp;&nbsp;bound to any window. </p>
<h2>Caveats</h2>
<p>Unlike most other callbacks, timers only occur once. </p>
<p> Unlike most other callbacks, you cannot deregister a timer callback. </p>
<p> Unlike most other callbacks, you can register an arbitrary number of timers. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutidlefunc/">glutIdleFunc</a>(3) <a href="/docs/linux/man/3-glutmainloop/">glutMainLoop</a>(3) <a href="/docs/linux/man/3-glutmainloopevent/">glutMainLoopEvent</a>(3)</p>
