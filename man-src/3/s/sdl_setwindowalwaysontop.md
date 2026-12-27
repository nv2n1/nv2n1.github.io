---
title: "SDL_SetWindowAlwaysOnTop(3)"
name: "sdl_setwindowalwaysontop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowalwaysontop/"
description: "SDL_SetWindowAlwaysOnTop – Set the window to always be above the others."
---

<p>SDL_SetWindowAlwaysOnTop – Set the window to always be above the others.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowAlwaysOnTop(SDL_Window *window, bool on_top);</code></pre><h2>DESCRIPTION</h2>
<p>This will add or remove the window's <b>SDL_WINDOW_ALWAYS_ON_TOP</b> flag. This will bring the window to the front and keep the window above the rest.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window of which to change the always on top state.</dd> 
<dt><i>on_top</i></dt> 
<dd>true to set the window always on top, false to disable.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowFlags</b>(3)</p>
