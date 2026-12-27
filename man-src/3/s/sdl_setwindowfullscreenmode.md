---
title: "SDL_SetWindowFullscreenMode(3)"
name: "sdl_setwindowfullscreenmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowfullscreenmode/"
description: "SDL_SetWindowFullscreenMode – Set the display mode to use when a window is visible and fullscreen."
---

<p>SDL_SetWindowFullscreenMode – Set the display mode to use when a window is visible and fullscreen.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowFullscreenMode(SDL_Window *window, const SDL_DisplayMode *mode);</code></pre><h2>DESCRIPTION</h2>
<p>This only affects the display mode used when the window is fullscreen. To change the window size when the window is not fullscreen, use <b>SDL_SetWindowSize</b>().</p>
<p>If the window is currently in the fullscreen state, this request is asynchronous on some windowing systems and the new mode dimensions may not be applied immediately upon the return of this function. If an immediate change is required, call <b>SDL_SyncWindow</b>() to block until the changes have taken effect.</p>
<p>When the new mode takes effect, an <b>SDL_EVENT_WINDOW_RESIZED</b> and/or an <b>SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED</b> event will be emitted with the new mode dimensions.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to affect.</dd> 
<dt><i>mode</i></dt> 
<dd>a pointer to the display mode to use, which can be NULL for borderless fullscreen desktop mode, or one of the fullscreen modes returned by <b>SDL_GetFullscreenDisplayModes</b>() to set an exclusive fullscreen mode.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowFullscreenMode</b>(3), <b>SDL_SetWindowFullscreen</b>(3), <b>SDL_SyncWindow</b>(3)</p>
