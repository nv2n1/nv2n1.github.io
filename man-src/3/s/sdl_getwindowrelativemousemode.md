---
title: "SDL_GetWindowRelativeMouseMode(3)"
name: "sdl_getwindowrelativemousemode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowrelativemousemode/"
description: "SDL_GetWindowRelativeMouseMode – Query whether relative mouse mode is enabled for a window."
---

<p>SDL_GetWindowRelativeMouseMode – Query whether relative mouse mode is enabled for a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
bool SDL_GetWindowRelativeMouseMode(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if relative mode is enabled for a window or false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowRelativeMouseMode</b>(3)</p>
