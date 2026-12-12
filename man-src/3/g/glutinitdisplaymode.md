---
title: "glutinitdisplaymode(3)"
name: "glutinitdisplaymode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutinitdisplaymode/"
description: "glutInitDisplayMode – Set the window creation display mode."
---

<p><code>glutInitDisplayMode</code> &#8211; Set the window creation display mode.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; window</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutInitDisplayMode unsigned int displayMode</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;displayMode Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Requested display mode bitmask.</p>
<h2>Description</h2>
<p>glutInitDisplayMode() allows you to control the mode for subsequent OpenGLUT windows. </p>
<p> Allowable Bf Sy<br/>
&nbsp;displayMode Ef<br/>
&nbsp;is a combination of: </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_RGB Ef<br/>
&nbsp;<br/>
 Red, green, blue framebuffer. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_RGBA Ef<br/>
&nbsp;<br/>
 Red, green, blue, alpha framebuffer. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_INDEX Ef<br/>
&nbsp;<br/>
 Indexed color framebuffer. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_SINGLE Ef<br/>
&nbsp;<br/>
 Single-buffered mode. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_DOUBLE Ef<br/>
&nbsp;<br/>
 Double-buffered mode. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_ACCUM Ef<br/>
&nbsp;<br/>
 Accumulation buffer. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_ALPHA Ef<br/>
&nbsp;<br/>
 Alpha channel. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_DEPTH Ef<br/>
&nbsp;<br/>
 Depth buffering. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_STENCIL Ef<br/>
&nbsp;<br/>
 Stencil buffering. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_MULTISAMPLE Ef<br/>
&nbsp;<br/>
 Multisampling mode. (not always available) </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_STEREO Ef<br/>
&nbsp;<br/>
 Left and right framebuffers. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_LUMINANCE Ef<br/>
&nbsp;<br/>
 Greyscale color mode. </p>
<p> Additionally, the following Bf Li<br/>
&nbsp;experimental Ef<br/>
&nbsp;&nbsp;features are implemented: </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_OFFSCREEN Ef<br/>
&nbsp;<br/>
 Offscreen windows are very much like onscreen windows that have been dragged off of the edge of the screen. The biggest issue is that offscreen windows do not support subwindows. Other than that, onscreen windows that are dragged off of the edge may not store graphics that you render (while Bf Sy<br/>
&nbsp;GLUT_OFFSCREEN Ef<br/>
&nbsp; windows do), and there is no way to drag an offscreen window onscreen for user interaction. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_BORDERLESS Ef<br/>
&nbsp;<br/>
 Borderless windows are very experimental, and their precise behavior is not set in stone. See also glutCreateMenuWindow(). </p>
<p> The following are Bf Li<br/>
&nbsp;defaults Ef<br/>
&nbsp;: </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_RGB Ef<br/>
&nbsp;<br/>
&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;GLUT_SINGLE Ef<br/>
&nbsp; </p>
<h2>Caveats</h2>
<p>Some display mode features were introduced by OpenGLUT. </p>
<p> Not all features or combinations of features are valid for all platforms. </p>
<p> There is no way to change the display mode of an open window. </p>
<h2>Bugs</h2>
<p>Bf Sy<br/>
&nbsp;GLUT_OFFSCREEN Ef<br/>
&nbsp;windows do not work with nVidia cards/drivers.&nbsp;&nbsp;(Both Win32 and X11) </p>
<p> Bf Sy<br/>
&nbsp;GLUT_BORDERLESS Ef<br/>
&nbsp;seems to vary by the window manager on X11, though twm&nbsp;(for example)&nbsp;performs very similarly to WIN32. But KDE&#8217;s window manager&nbsp;(for example)&nbsp;does not let you send keystrokes to borderless windows without OpenGLUT hacks. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutcreatemenuwindow/">glutCreateMenuWindow</a>(3) <a href="/docs/linux/man/3-glutinit/">glutInit</a>(3) <a href="/docs/linux/man/3-glutinitwindowsize/">glutInitWindowSize</a>(3) <a href="/docs/linux/man/3-glutinitwindowposition/">glutInitWindowPosition</a>(3) <a href="/docs/linux/man/3-glutinitdisplaystring/">glutInitDisplayString</a>(3) <a href="/docs/linux/man/3-glutswapbuffers/">glutSwapBuffers</a>(3)</p>
