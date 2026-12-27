---
title: "SDL_GetWindowProgressState(3)"
name: "sdl_getwindowprogressstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowprogressstate/"
description: "SDL_GetWindowProgressState – Get the state of the progress bar for the given window’s taskbar icon."
---

<p>SDL_GetWindowProgressState – Get the state of the progress bar for the given window’s taskbar icon.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_ProgressState SDL_GetWindowProgressState(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to get the current progress state from.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the progress state, or <b>SDL_PROGRESS_STATE_INVALID</b> on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
