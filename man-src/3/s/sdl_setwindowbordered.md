---
title: "SDL_SetWindowBordered(3)"
name: "sdl_setwindowbordered"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowbordered/"
description: "SDL_SetWindowBordered – Set the border state of a window."
---

<p>SDL_SetWindowBordered – Set the border state of a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowBordered(SDL_Window *window, bool bordered);</code></pre><h2>DESCRIPTION</h2>
<p>This will add or remove the window's <b>SDL_WINDOW_BORDERLESS</b> flag and add or remove the border from the actual window. This is a no-op if the window's border already matches the requested state.</p>
<p>You can't change the border state of a fullscreen window.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window of which to change the border state.</dd> 
<dt><i>bordered</i></dt> 
<dd>false to remove border, true to add border.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowFlags</b>(3)</p>
