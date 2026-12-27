---
title: "SDL_GetWindowFullscreenMode(3)"
name: "sdl_getwindowfullscreenmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowfullscreenmode/"
description: "SDL_GetWindowFullscreenMode – Query the display mode to use when a window is visible at fullscreen."
---

<p>SDL_GetWindowFullscreenMode – Query the display mode to use when a window is visible at fullscreen.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
const SDL_DisplayMode * SDL_GetWindowFullscreenMode(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>*) Returns a pointer to the exclusive fullscreen mode to use or NULL for borderless fullscreen desktop mode.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowFullscreenMode</b>(3), <b>SDL_SetWindowFullscreen</b>(3)</p>
