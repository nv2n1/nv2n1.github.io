---
title: "SDL_SetWindowProgressValue(3)"
name: "sdl_setwindowprogressvalue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowprogressvalue/"
description: "SDL_SetWindowProgressValue – Sets the value of the progress bar for the given window’s taskbar icon."
---

<p>SDL_SetWindowProgressValue – Sets the value of the progress bar for the given window’s taskbar icon.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowProgressValue(SDL_Window *window, float value);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window whose progress value is to be modified.</dd> 
<dt><i>value</i></dt> 
<dd>the progress value in the range of [0.0f - 1.0f]. If the value is outside the valid range, it gets clamped.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
