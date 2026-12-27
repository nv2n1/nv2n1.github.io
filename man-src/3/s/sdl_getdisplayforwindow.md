---
title: "SDL_GetDisplayForWindow(3)"
name: "sdl_getdisplayforwindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdisplayforwindow/"
description: "SDL_GetDisplayForWindow – Get the display associated with a window."
---

<p>SDL_GetDisplayForWindow – Get the display associated with a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_DisplayID SDL_GetDisplayForWindow(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the instance ID of the display containing the center of the window on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDisplayBounds</b>(3), <b>SDL_GetDisplays</b>(3)</p>
