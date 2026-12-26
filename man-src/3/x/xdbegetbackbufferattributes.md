---
title: "xdbegetbackbufferattributes(3)"
name: "xdbegetbackbufferattributes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdbegetbackbufferattributes/"
description: "XdbeGetBackBufferAttributes – returns attributes of a DBE buffer."
---

<p>XdbeGetBackBufferAttributes – returns attributes of a DBE buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xdbe.h&gt;
XdbeBackBufferAttributes *XdbeGetBackBufferAttributes(
  
   Display *dpy,
  
   XdbeBackBuffer buffer)</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the attributes associated with the specified buffer.</p>
<p>The <i>XdbeBackBufferAttributes</i> structure has the following fields:</p>

<p>Window window window that buffer belongs to</p>
<p>If buffer is not a valid <i>XdbeBackBuffer,</i> window returns None.</p>
<p>The returned <i>XdbeBackBufferAttributes</i> structure can be freed with the Xlib function <b>Xfree().</b></p> <h2>SEE ALSO</h2>
<p>DBE, <i>XdbeAllocateBackBufferName(),</i> <i>XdbeBeginIdiom(),</i> <i>XdbeDeallocateBackBufferName(),</i> <i>XdbeEndIdiom(),</i> <i>XdbeFreeVisualInfo(),</i> <i>XdbeGetVisualInfo(),</i> <i>XdbeQueryExtension(),</i> <i>XdbeSwapBuffers().</i></p>
