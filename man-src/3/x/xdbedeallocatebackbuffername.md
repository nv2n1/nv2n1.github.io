---
title: "xdbedeallocatebackbuffername(3)"
name: "xdbedeallocatebackbuffername"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdbedeallocatebackbuffername/"
description: "XdbeDeallocateBackBufferName – frees a DBE buffer."
---

<p>XdbeDeallocateBackBufferName – frees a DBE buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xdbe.h&gt;
Status XdbeDeallocateBackBufferName(
  
   Display *dpy,
  
   XdbeBackBuffer buffer)</code></pre><h2>DESCRIPTION</h2>
<p>This function frees a drawable ID, buffer, that was obtained via <b>XdbeAllocateBackBufferName().</b> The buffer must be a valid name for the back buffer of a window, or a protocol error results.</p> <h2>ERRORS</h2>
<dl> 
<dt>BadBuffer</dt> 
<dd>The specified buffer is not associated with a window.</dd>
</dl> <h2>SEE ALSO</h2>
<p>DBE, <i>XdbeAllocateBackBufferName(),</i> <i>XdbeBeginIdiom(),</i> <i>XdbeEndIdiom(),</i> <i>XdbeFreeVisualInfo(),</i> <i>XdbeGetBackBufferAttributes(),</i> <i>XdbeGetVisualInfo(),</i> <i>XdbeQueryExtension(),</i> <i>XdbeSwapBuffers().</i></p>
