---
title: "glutcopycolormap(3)"
name: "glutcopycolormap"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glutcopycolormap/"
description: "glutCopyColormap – Copies a color map between windows."
---

<p><code>glutCopyColormap</code> &#8211; Copies a color map between windows.</p>
<h2>Library</h2>
<p>OpenGLUT &#8211; colormap</p>
<h2>Synopsis</h2>
<p>In openglut.h Ft void Fn glutCopyColormap int window</p>
<h2>Parameters</h2>
<p>Bf Em<br/>
&nbsp;window Ef<br/>
&nbsp;&nbsp;&nbsp;&nbsp;The window to copy&nbsp; Bf Li<br/>
&nbsp;to Ef<br/>
&nbsp;</p>
<h2>Description</h2>
<p>Allows you to copy an entire color map from one window to another. This function copies Bf Em<br/>
&nbsp;from Ef<br/>
&nbsp;&nbsp;the&nbsp; Bf Li<br/>
&nbsp;current window Ef<br/>
&nbsp;.&nbsp;&nbsp;It copies Bf Em<br/>
&nbsp;to Ef<br/>
&nbsp;&nbsp;the indicated&nbsp; Bf Sy<br/>
&nbsp;window. Ef<br/>
&nbsp; Respects the current layer setting. </p>
<h2>Bugs</h2>
<p>Unimplemented. </p>
<h2>See Also</h2>
<p><a href="/docs/linux/man/3-glutsetcolor/">glutSetColor</a>(3) <a href="/docs/linux/man/3-glutgetcolor/">glutGetColor</a>(3)</p>
