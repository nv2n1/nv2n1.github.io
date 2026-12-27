---
title: "SDL_SetWindowFocusable(3)"
name: "sdl_setwindowfocusable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowfocusable/"
description: "SDL_SetWindowFocusable – Set whether the window may have input focus."
---

<p>SDL_SetWindowFocusable – Set whether the window may have input focus.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowFocusable(SDL_Window *window, bool focusable);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to set focusable state.</dd> 
<dt><i>focusable</i></dt> 
<dd>true to allow input focus, false to not allow input focus.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
