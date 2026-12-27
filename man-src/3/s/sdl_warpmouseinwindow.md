---
title: "SDL_WarpMouseInWindow(3)"
name: "sdl_warpmouseinwindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_warpmouseinwindow/"
description: "SDL_WarpMouseInWindow – Move the mouse cursor to the given position within the window."
---

<p>SDL_WarpMouseInWindow – Move the mouse cursor to the given position within the window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
void SDL_WarpMouseInWindow(SDL_Window *window,
                       float x, float y);</code></pre><h2>DESCRIPTION</h2>
<p>This function generates a mouse motion event if relative mode is not enabled. If relative mode is enabled, you can force mouse events for the warp by setting the <b>SDL_HINT_MOUSE_RELATIVE_WARP_MOTION</b> hint.</p>
<p>Note that this function will appear to succeed, but not actually move the mouse when used over Microsoft Remote Desktop.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to move the mouse into, or NULL for the current mouse focus.</dd> 
<dt><i>x</i></dt> 
<dd>the x coordinate within the window.</dd> 
<dt><i>y</i></dt> 
<dd>the y coordinate within the window.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_WarpMouseGlobal</b>(3)</p>
