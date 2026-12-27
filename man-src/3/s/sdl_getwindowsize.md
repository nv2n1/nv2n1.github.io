---
title: "SDL_GetWindowSize(3)"
name: "sdl_getwindowsize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowsize/"
description: "SDL_GetWindowSize – Get the size of a window's client area."
---

<p>SDL_GetWindowSize – Get the size of a window's client area.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GetWindowSize(SDL_Window *window, int *w, int *h);</code></pre><h2>DESCRIPTION</h2>
<p>The window pixel size may differ from its window coordinate size if the window is on a high pixel density display. Use <b>SDL_GetWindowSizeInPixels</b>() or <b>SDL_GetRenderOutputSize</b>() to get the real client area size in pixels.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query the width and height from.</dd> 
<dt><i>w</i></dt> 
<dd>a pointer filled in with the width of the window, may be NULL.</dd> 
<dt><i>h</i></dt> 
<dd>a pointer filled in with the height of the window, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderOutputSize</b>(3), <b>SDL_GetWindowSizeInPixels</b>(3), <b>SDL_SetWindowSize</b>(3), <b>SDL_EVENT_WINDOW_RESIZED</b>(3)</p>
