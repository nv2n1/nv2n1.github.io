---
title: "SDL_SetWindowProgressState(3)"
name: "sdl_setwindowprogressstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowprogressstate/"
description: "SDL_SetWindowProgressState – Sets the state of the progress bar for the given window’s taskbar icon."
---

<p>SDL_SetWindowProgressState – Sets the state of the progress bar for the given window’s taskbar icon.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowProgressState(SDL_Window *window, SDL_ProgressState state);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window whose progress state is to be modified.</dd> 
<dt><i>state</i></dt> 
<dd>the progress state. <b>SDL_PROGRESS_STATE_NONE</b> stops displaying the progress bar.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
