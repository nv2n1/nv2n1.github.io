---
title: "xdbeswapbuffers(3)"
name: "xdbeswapbuffers"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdbeswapbuffers/"
description: "XdbeSwapBuffers – swaps front and back DBE buffers."
---

<p>XdbeSwapBuffers – swaps front and back DBE buffers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xdbe.h&gt;
Status XdbeSwapBuffers(
  
   Display *dpy,
  
   XdbeSwapInfo *swap_info,
  
   int num_windows)</code></pre><h2>DESCRIPTION</h2>
<p>This function swaps the front and back buffers for a list of windows. The argument <i>num_windows</i> specifies how many windows are to have their buffers swapped; it is the number of elements in the <i>swap_info</i> array. The argument <i>swap_info</i> specifies the information needed per window to do the swap.</p>
<p>The <i>XdbeSwapInfo</i> structure has the following fields:</p>
<p> <br/> Window swap_window <br/> XdbeSwapAction swap_action</p>
<p><i>swap_window</i> specifies the window for which to swap buffers. <i>swap_action</i> specifies the swap action to use for this <i>swap_window.</i></p>
<p><i>swap_action</i> determines what will happen to the new back buffer of the <i>swap_window</i> it is paired with in the list in addition to making the old back buffer become visible. The defined actions are as follows:</p>

<dl> 
<dt>XdbeUndefined</dt> 
<dd>The contents of the new back buffer become undefined. This may be the most efficient action since it allows the implementation to discard the contents of the buffer if it needs to.</dd> 
<dt>XdbeBackground</dt> 
<dd>The unobscured region of the new back buffer will be tiled with the window background. The background action allows devices to use a fast clear capability during a swap.</dd> 
<dt>XdbeUntouched</dt> 
<dd>The unobscured region of the new back buffer will be unmodified by the swap.</dd> 
<dt>XdbeCopied</dt> 
<dd>The unobscured region of the new back buffer will be the contents of the old back buffer</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt>BadMatch</dt> 
<dd>A non-double-buffered window was specified or a window was specified twice.</dd> 
<dt>BadWindow</dt> 
<dd>An invalid window was specified.</dd> 
<dt>BadValue</dt> 
<dd>An invalid swap action was specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p>DBE, <i>XdbeAllocateBackBufferName(),</i> <i>XdbeBeginIdiom(),</i> <i>XdbeDeallocateBackBufferName(),</i> <i>XdbeEndIdiom(),</i> <i>XdbeFreeVisualInfo(),</i> <i>XdbeGetBackBufferAttributes(),</i> <i>XdbeGetVisualInfo(),</i> <i>XdbeQueryExtension().</i></p>
