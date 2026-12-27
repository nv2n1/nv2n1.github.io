---
title: "SDL_SetWindowResizable(3)"
name: "sdl_setwindowresizable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowresizable/"
description: "SDL_SetWindowResizable – Set the user-resizable state of a window."
---

<p>SDL_SetWindowResizable – Set the user-resizable state of a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowResizable(SDL_Window *window, bool resizable);</code></pre><h2>DESCRIPTION</h2>
<p>This will add or remove the window's <b>SDL_WINDOW_RESIZABLE</b> flag and allow/disallow user resizing of the window. This is a no-op if the window's resizable state already matches the requested state.</p>
<p>You can't change the resizable state of a fullscreen window.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window of which to change the resizable state.</dd> 
<dt><i>resizable</i></dt> 
<dd>true to allow resizing, false to disallow.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowFlags</b>(3)</p>
