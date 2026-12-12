---
title: "glutdisplayfunc(3)"
name: "glutdisplayfunc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutdisplayfunc/"
description: "glutDisplayFunc – Sets the Display callback for the current window."
---

<p><code>glutDisplayFunc</code> &#8211; Sets the Display callback for the current window.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; windowcallback</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutDisplayFunc void( *callback )( void )</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;callback Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Client function for normal redisplay event.</p>
<h2>Description</h2>
<p>Sets the display callback for the Bf Li<br/>
&nbsp;current window Ef<br/>
&nbsp;. All windows, including subwindows, Bf Em<br/>
&nbsp;must Ef<br/>
&nbsp;&nbsp;have a display callback registered. OpenGLUT will call the Bf Sy<br/>
&nbsp;callback Ef<br/>
&nbsp;function whenever it thinks that the window may require updating. </p>
<p> This callback is bound to the Bf Li<br/>
&nbsp;current window Ef<br/>
&nbsp;. </p>
<h2>Caveats</h2>
<p>Unlike most callbacks, it is illegal to try to disable the display callback by setting it to Bf Sy<br/>
&nbsp;NULL Ef<br/>
&nbsp;. </p>
<p> Multiple redisplays may be coalesced into a single event for invoking the Bf Sy<br/>
&nbsp;callback Ef<br/>
&nbsp;only once. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutpostredisplay/">glutPostRedisplay</a>(3) <a href="/docs/linux/man/3-glutoverlaydisplayfunc/">glutOverlayDisplayFunc</a>(3)</p>
