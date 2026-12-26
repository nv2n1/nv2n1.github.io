---
title: "xdbefreevisualinfo(3)"
name: "xdbefreevisualinfo"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdbefreevisualinfo/"
description: "XdbeFreeVisualInfo – frees information returned by XdbeGetVisualInfo()."
---

<p>XdbeFreeVisualInfo – frees information returned by <b>XdbeGetVisualInfo().</b></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xdbe.h&gt;
void XdbeFreeVisualInfo(
  
   XdbeScreenVisualInfo *visual_info)</code></pre><h2>DESCRIPTION</h2>
<p>This function frees the list of XdbeScreenVisualInfo returned by the function <b>XdbeGetVisualInfo().</b></p> <h2>SEE ALSO</h2>
<p>DBE, <i>XdbeAllocateBackBufferName(),</i> <i>XdbeBeginIdiom(),</i> <i>XdbeDeallocateBackBufferName(),</i> <i>XdbeEndIdiom(),</i> <i>XdbeGetBackBufferAttributes(),</i> <i>XdbeGetVisualInfo(),</i> <i>XdbeQueryExtension(),</i> <i>XdbeSwapBuffers().</i></p>
