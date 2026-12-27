---
title: "SDL_SetWindowMinimumSize(3)"
name: "sdl_setwindowminimumsize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowminimumsize/"
description: "SDL_SetWindowMinimumSize – Set the minimum size of a window's client area."
---

<p>SDL_SetWindowMinimumSize – Set the minimum size of a window's client area.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowMinimumSize(SDL_Window *window, int min_w, int min_h);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to change.</dd> 
<dt><i>min_w</i></dt> 
<dd>the minimum width of the window, or 0 for no limit.</dd> 
<dt><i>min_h</i></dt> 
<dd>the minimum height of the window, or 0 for no limit.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowMinimumSize</b>(3), <b>SDL_SetWindowMaximumSize</b>(3)</p>
