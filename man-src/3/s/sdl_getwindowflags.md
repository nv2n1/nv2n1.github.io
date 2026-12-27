---
title: "SDL_GetWindowFlags(3)"
name: "sdl_getwindowflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowflags/"
description: "SDL_GetWindowFlags – Get the window flags."
---

<p>SDL_GetWindowFlags – Get the window flags.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_WindowFlags SDL_GetWindowFlags(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a mask of the <b>SDL_WindowFlags</b> associated with <b>window</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateWindow</b>(3), <b>SDL_HideWindow</b>(3), <b>SDL_MaximizeWindow</b>(3), <b>SDL_MinimizeWindow</b>(3), <b>SDL_SetWindowFullscreen</b>(3), <b>SDL_SetWindowMouseGrab</b>(3), <b>SDL_SetWindowFillDocument</b>(3), <b>SDL_ShowWindow</b>(3)</p>
