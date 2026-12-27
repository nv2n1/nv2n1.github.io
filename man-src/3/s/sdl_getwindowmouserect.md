---
title: "SDL_GetWindowMouseRect(3)"
name: "sdl_getwindowmouserect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowmouserect/"
description: "SDL_GetWindowMouseRect – Get the mouse confinement rectangle of a window."
---

<p>SDL_GetWindowMouseRect – Get the mouse confinement rectangle of a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
const SDL_Rect * SDL_GetWindowMouseRect(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>*) Returns a pointer to the mouse confinement rectangle of a window, or NULL if there isn't one.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowMouseRect</b>(3), <b>SDL_GetWindowMouseGrab</b>(3), <b>SDL_SetWindowMouseGrab</b>(3)</p>
