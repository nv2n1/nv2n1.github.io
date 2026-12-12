---
title: "xdbeallocatebackbuffername(3)"
name: "xdbeallocatebackbuffername"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdbeallocatebackbuffername/"
description: "XdbeAllocateBackBufferName - allocates a DBE buffer."
---

XdbeAllocateBackBufferName - allocates a DBE buffer. 

<h2>Synopsis</h2>#include &lt;X11/extensions/Xdbe.h&gt; 

 XdbeBackBuffer XdbeAllocateBackBufferName( 
&nbsp;&nbsp;&nbsp;&nbsp;Display&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;*dpy, 
&nbsp;&nbsp;&nbsp;&nbsp;Window&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;window, 
&nbsp;&nbsp;&nbsp;&nbsp;XdbeSwapAction swap_action)
<h2>Description</h2>This function returns a drawable ID used to refer to the back buffer of the specified window. The swap_action is a hint to indicate the swap action that will likely be used in subsequent calls to <b>XdbeSwapBuffers().</b> The actual swap action used in calls to <b>XdbeSwapBuffers()</b> does not have to be the same as the swap_action passed to this function, though clients are encouraged to provide accurate information whenever possible.
<h2>Errors</h2><dl COMPACT><dt>BadAlloc
</dt><dt>BadIDChoice
</dt><dt>BadMatch
</dt><dd>The specified window is not an InputOutput window or its visual does not support DBE.
</dd><dt>BadValue
</dt><dd>An invalid swap action was specified.
</dd><dt>BadWindow
</dt><dd>An invalid window was specified.</dd></dl><h2>See Also</h2>DBE, <i>XdbeBeginIdiom(),</i> <i>XdbeDeallocateBackBufferName(),</i> <i>XdbeEndIdiom(),</i> <i>XdbeFreeVisualInfo(),</i> <i>XdbeGetBackBufferAttributes(),</i> <i>XdbeGetVisualInfo(),</i> <i>XdbeQueryExtension(),</i> <i>XdbeSwapBuffers().</i>
