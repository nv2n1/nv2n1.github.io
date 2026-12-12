---
title: "glutstrokecharacter(3)"
name: "glutstrokecharacter"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutstrokecharacter/"
description: "glutStrokeCharacter – Draw a stroked character."
---

<p><code>glutStrokeCharacter</code> &#8211; Draw a stroked character.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; fonts</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutStrokeCharacter void *fontID int character</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;fontID Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;A GLUT stroked font identifier. </p>
<p> Bf Em<br/>
&nbsp;character Ef<br/>
&nbsp;An ASCII character other than NUL.</p>
<h2>Description</h2>
<p>This function draws one Bf Sy<br/>
&nbsp;character Ef<br/>
&nbsp;from one stroked font (selected by Bf Sy<br/>
&nbsp;fontID) Ef<br/>
&nbsp; using OpenGL Bf Sy<br/>
&nbsp;GL_LINE_STRIP. Ef<br/>
&nbsp;&nbsp;These characters are drawn at the origin in model space. The the model space origin is translated at the end, according to the Bf Sy<br/>
&nbsp;character Ef<br/>
&nbsp;width in&nbsp; Bf Sy<br/>
&nbsp;fontID. Ef<br/>
&nbsp; </p>
<p> Does nothing if:<br/>
&nbsp;&#8211; The&nbsp; Bf Sy<br/>
&nbsp;fontID Ef<br/>
&nbsp;is invalid.<br/>
&nbsp;&#8211; The&nbsp; Bf Sy<br/>
&nbsp;character Ef<br/>
&nbsp;is out of the font&#8217;s range. </p>
<h2>See Also</h2>
<p>glBegin(3) glTranslatef(3) <a href="/docs/linux/man/3-glutstrokewidth/">glutStrokeWidth</a>(3) <a href="/docs/linux/man/3-glutstrokestring/">glutStrokeString</a>(3) <a href="/docs/linux/man/3-glutstrokeheight/">glutStrokeHeight</a>(3) <a href="/docs/linux/man/3-glutbitmapcharacter/">glutBitmapCharacter</a>(3)</p>
