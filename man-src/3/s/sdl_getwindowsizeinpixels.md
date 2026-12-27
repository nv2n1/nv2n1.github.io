---
title: "SDL_GetWindowSizeInPixels(3)"
name: "sdl_getwindowsizeinpixels"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowsizeinpixels/"
description: "SDL_GetWindowSizeInPixels – Get the size of a window's client area, in pixels."
---

<p>SDL_GetWindowSizeInPixels – Get the size of a window's client area, in pixels.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GetWindowSizeInPixels(SDL_Window *window, int *w, int *h);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window from which the drawable size should be queried.</dd> 
<dt><i>w</i></dt> 
<dd>a pointer to variable for storing the width in pixels, may be NULL.</dd> 
<dt><i>h</i></dt> 
<dd>a pointer to variable for storing the height in pixels, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateWindow</b>(3), <b>SDL_GetWindowSize</b>(3)</p>
