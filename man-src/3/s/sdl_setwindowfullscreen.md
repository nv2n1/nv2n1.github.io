---
title: "SDL_SetWindowFullscreen(3)"
name: "sdl_setwindowfullscreen"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowfullscreen/"
description: "SDL_SetWindowFullscreen – Request that the window's fullscreen state be changed."
---

<p>SDL_SetWindowFullscreen – Request that the window's fullscreen state be changed.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowFullscreen(SDL_Window *window, bool fullscreen);</code></pre><h2>DESCRIPTION</h2>
<p>By default a window in fullscreen state uses borderless fullscreen desktop mode, but a specific exclusive display mode can be set using <b>SDL_SetWindowFullscreenMode</b>().</p>
<p>On some windowing systems this request is asynchronous and the new fullscreen state may not have have been applied immediately upon the return of this function. If an immediate change is required, call <b>SDL_SyncWindow</b>() to block until the changes have taken effect.</p>
<p>When the window state changes, an <b>SDL_EVENT_WINDOW_ENTER_FULLSCREEN</b> or <b>SDL_EVENT_WINDOW_LEAVE_FULLSCREEN</b> event will be emitted. Note that, as this is just a request, it can be denied by the windowing system.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to change.</dd> 
<dt><i>fullscreen</i></dt> 
<dd>true for fullscreen mode, false for windowed mode.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowFullscreenMode</b>(3), <b>SDL_SetWindowFullscreenMode</b>(3), <b>SDL_SyncWindow</b>(3), <b>SDL_WINDOW_FULLSCREEN</b>(3)</p>
