---
title: "glutinitdisplaystring(3)"
name: "glutinitdisplaystring"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutinitdisplaystring/"
description: "glutInitDisplayString – Set the window creation display mode."
---

<p><code>glutInitDisplayString</code> &#8211; Set the window creation display mode.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; window</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutInitDisplayString const char *displayMode</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;displayMode Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Requested display mode string.</p>
<h2>Description</h2>
<p>glutInitDisplayString() permits you to define a display mode for subsequent windows that you open. In most regards, control is at least as fine as with glutInitDisplaymode(). </p>
<p> The Bf Sy<br/>
&nbsp;displayMode Ef<br/>
&nbsp;parameter is case-sensitive, and tokens are separated by ASCII TABs (	) and SPACEs. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;index Ef<br/>
&nbsp;<br/>
 Enables Bf Sy<br/>
&nbsp;GLUT_INDEX. Ef<br/>
&nbsp; </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;luminance Ef<br/>
&nbsp;<br/>
 Enables Bf Sy<br/>
&nbsp;GLUT_LUMINANCE. Ef<br/>
&nbsp; Enables Bf Sy<br/>
&nbsp;GLUT_STENCIL. Ef<br/>
&nbsp; </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;red Ef<br/>
&nbsp;<br/>
 Number of red channel bits. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;green Ef<br/>
&nbsp;<br/>
 Number of green channel bits. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;blue Ef<br/>
&nbsp;<br/>
 Number of blue channel bits. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;alpha Ef<br/>
&nbsp;<br/>
 Number of alpha channel bits. Enables Bf Sy<br/>
&nbsp;GLUT_ALPHA. Ef<br/>
&nbsp; </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;rgb Ef<br/>
&nbsp;<br/>
 Number of Bf Sy<br/>
&nbsp;RGB Ef<br/>
&nbsp;channel bits, no aplha bits. Enables Bf Sy<br/>
&nbsp;GLUT_RGB. Ef<br/>
&nbsp; </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;rgba Ef<br/>
&nbsp;<br/>
 Number of Bf Sy<br/>
&nbsp;RGBA Ef<br/>
&nbsp;channel bits. Enables Bf Sy<br/>
&nbsp;GLUT_RGBA. Ef<br/>
&nbsp; </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;depth Ef<br/>
&nbsp;<br/>
 Number of depth buffer bits. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;stencil Ef<br/>
&nbsp;<br/>
 Number of stencil buffer bits. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;double Ef<br/>
&nbsp;<br/>
 Enables Bf Sy<br/>
&nbsp;GLUT_DOUBLE. Ef<br/>
&nbsp; </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;single Ef<br/>
&nbsp;<br/>
 Enables Bf Sy<br/>
&nbsp;GLUT_SINGLE. Ef<br/>
&nbsp; </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;stereo Ef<br/>
&nbsp;<br/>
 Enables Bf Sy<br/>
&nbsp;GLUT_STERO. Ef<br/>
&nbsp; </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;acca Ef<br/>
&nbsp;<br/>
 Number of Bf Sy<br/>
&nbsp;RGBA Ef<br/>
&nbsp;accumulation bits. Enables Bf Sy<br/>
&nbsp;GLUT_ACCUM. Ef<br/>
&nbsp; </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;acc Ef<br/>
&nbsp;<br/>
 Number of Bf Sy<br/>
&nbsp;RGB Ef<br/>
&nbsp;accumulation bits. Enables Bf Sy<br/>
&nbsp;GLUT_ACCUM. Ef<br/>
&nbsp; </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;samples Ef<br/>
&nbsp;<br/>
 Number of samples for GLX&#8217;s Bf Sy<br/>
&nbsp;SGIS_Multisample. Ef<br/>
&nbsp; Enables Bf Sy<br/>
&nbsp;GLUT_MULTISAMPLE. Ef<br/>
&nbsp; </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;buffer Ef<br/>
&nbsp;<br/>
 [TODO] Sets bits in index mode? </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;conformant Ef<br/>
&nbsp;<br/>
 [TODO] Conformant with what? Enables Bf Sy<br/>
&nbsp;GLUT_DEPTH. Ef<br/>
&nbsp; </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;slow Ef<br/>
&nbsp;<br/>
 [TODO] Indicates if a frame-buffer is slow. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;num Ef<br/>
&nbsp;<br/>
 [TODO] Appears to select a frame-buffer configuration by number from an unspecified list. Probably very non-portable. </p>
<p> A special capability name indicating where the value represents the Nth frame buffer configuration matching the description string </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;win32pdf Ef<br/>
&nbsp;<br/>
 Win32 specific: Pixel Format Descriptor </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;win32pfd Ef<br/>
&nbsp;<br/>
 Win32 specific: Pixel Format Descriptor </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;xvisual Ef<br/>
&nbsp;<br/>
 X11 specific: X Visual </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;xstaticgray Ef<br/>
&nbsp;<br/>
 X11 specific: &quot;staticgray&quot; mode. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;xgrayscale Ef<br/>
&nbsp;<br/>
 X11 specific: &quot;grayscale&quot; mode. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;xstaticcolor Ef<br/>
&nbsp;<br/>
 X11 specific: &quot;staticcolor&quot; mode. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;xpseudocolor Ef<br/>
&nbsp;<br/>
 X11 specific: &quot;pseudocolor&quot; mode. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;xtruecolor Ef<br/>
&nbsp;<br/>
 X11 specific: &quot;trueolor&quot; mode. </p>
<p>&nbsp;&#8211;&nbsp; Bf Sy<br/>
&nbsp;xdirectcolor Ef<br/>
&nbsp;<br/>
 X11 specific: &quot;directcolor&quot; mode. </p>
<h2>Caveats</h2>
<p>Conflicting modes, such as Bf Sy<br/>
&nbsp;single Ef<br/>
&nbsp;and&nbsp; Bf Sy<br/>
&nbsp;double Ef<br/>
&nbsp;have the same interaction as for glutInitDisplayMode(). </p>
<h2>Todo</h2>
<p>Bf Sy<br/>
&nbsp;GLUT_BORDERLESS Ef<br/>
&nbsp;and&nbsp; Bf Sy<br/>
&nbsp;GLUT_OFFSCREEN Ef<br/>
&nbsp;are not represented. </p>
<p> Not all features appear to be implemented. In particular, numeric parameters and comparator specifications are lacking. See GLUT 3.7 sources for example. </p>
<p> PyOpenGL &lt;a href=&quot;<a rel="nofollow" href="http://pyopengl.sourceforge.net/documentation/manual/glutInitDisplayString.3GLUT.html">http://pyopengl.sourceforge.net/documentation/manual/glutInitDisplayString.3GLUT.html</a>&quot;&gt; glutInitDisplayString&lt;/a&gt; documentation. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutinit/">glutInit</a>(3) <a href="/docs/linux/man/3-glutinitwindowposition/">glutInitWindowPosition</a>(3) <a href="/docs/linux/man/3-glutinitwindowsize/">glutInitWindowSize</a>(3) <a href="/docs/linux/man/3-glutinitdisplaymode/">glutInitDisplayMode</a>(3)</p>
