---
title: "SDL_GetWindowMouseGrab(3)"
name: "sdl_getwindowmousegrab"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowmousegrab/"
description: "SDL_GetWindowMouseGrab – Get a window's mouse grab mode."
---

<p>SDL_GetWindowMouseGrab – Get a window's mouse grab mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GetWindowMouseGrab(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if mouse is grabbed, and false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowMouseRect</b>(3), <b>SDL_SetWindowMouseRect</b>(3), <b>SDL_SetWindowMouseGrab</b>(3), <b>SDL_SetWindowKeyboardGrab</b>(3)</p>
