---
title: "SDL_SetWindowRelativeMouseMode(3)"
name: "sdl_setwindowrelativemousemode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowrelativemousemode/"
description: "SDL_SetWindowRelativeMouseMode – Set relative mouse mode for a window."
---

<p>SDL_SetWindowRelativeMouseMode – Set relative mouse mode for a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
bool SDL_SetWindowRelativeMouseMode(SDL_Window *window, bool enabled);</code></pre><h2>DESCRIPTION</h2>
<p>While the window has focus and relative mouse mode is enabled, the cursor is hidden, the mouse position is constrained to the window, and SDL will report continuous relative mouse motion even if the mouse is at the edge of the window.</p>
<p>If you'd like to keep the mouse position fixed while in relative mode you can use <b>SDL_SetWindowMouseRect</b>(). If you'd like the cursor to be at a specific location when relative mode ends, you should use <b>SDL_WarpMouseInWindow</b>() before disabling relative mode.</p>
<p>This function will flush any pending mouse motion for this window.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to change.</dd> 
<dt><i>enabled</i></dt> 
<dd>true to enable relative mode, false to disable.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowRelativeMouseMode</b>(3)</p>
