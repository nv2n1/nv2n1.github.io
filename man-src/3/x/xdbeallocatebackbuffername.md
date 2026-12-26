---
title: "xdbeallocatebackbuffername(3)"
name: "xdbeallocatebackbuffername"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdbeallocatebackbuffername/"
description: "XdbeAllocateBackBufferName – allocates a DBE buffer."
---

<p>XdbeAllocateBackBufferName – allocates a DBE buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xdbe.h&gt;
XdbeBackBuffer XdbeAllocateBackBufferName(
  
   Display *dpy,
  
   Window window,
  
   XdbeSwapAction swap_action)</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a drawable ID used to refer to the back buffer of the specified window. The swap_action is a hint to indicate the swap action that will likely be used in subsequent calls to <b>XdbeSwapBuffers().</b> The actual swap action used in calls to <b>XdbeSwapBuffers()</b> does not have to be the same as the swap_action passed to this function, though clients are encouraged to provide accurate information whenever possible.</p> <h2>ERRORS</h2>
<dl> 
<dt>BadAlloc</dt> 
 
<dt>BadIDChoice</dt> 
 
<dt>BadMatch</dt> 
<dd>The specified window is not an InputOutput window or its visual does not support DBE.</dd> 
<dt>BadValue</dt> 
<dd>An invalid swap action was specified.</dd> 
<dt>BadWindow</dt> 
<dd>An invalid window was specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p>DBE, <i>XdbeBeginIdiom(),</i> <i>XdbeDeallocateBackBufferName(),</i> <i>XdbeEndIdiom(),</i> <i>XdbeFreeVisualInfo(),</i> <i>XdbeGetBackBufferAttributes(),</i> <i>XdbeGetVisualInfo(),</i> <i>XdbeQueryExtension(),</i> <i>XdbeSwapBuffers().</i></p>
