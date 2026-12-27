---
title: "SDL_FlashWindow(3)"
name: "sdl_flashwindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_flashwindow/"
description: "SDL_FlashWindow – Request a window to demand attention from the user."
---

<p>SDL_FlashWindow – Request a window to demand attention from the user.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_FlashWindow(SDL_Window *window, SDL_FlashOperation operation);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to be flashed.</dd> 
<dt><i>operation</i></dt> 
<dd>the operation to perform.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
