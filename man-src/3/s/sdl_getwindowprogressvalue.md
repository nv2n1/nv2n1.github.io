---
title: "SDL_GetWindowProgressValue(3)"
name: "sdl_getwindowprogressvalue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowprogressvalue/"
description: "SDL_GetWindowProgressValue – Get the value of the progress bar for the given window’s taskbar icon."
---

<p>SDL_GetWindowProgressValue – Get the value of the progress bar for the given window’s taskbar icon.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
float SDL_GetWindowProgressValue(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to get the current progress value from.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the progress value in the range of [0.0f - 1.0f], or -1.0f on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
