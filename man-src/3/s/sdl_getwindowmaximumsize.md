---
title: "SDL_GetWindowMaximumSize(3)"
name: "sdl_getwindowmaximumsize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowmaximumsize/"
description: "SDL_GetWindowMaximumSize – Get the maximum size of a window's client area."
---

<p>SDL_GetWindowMaximumSize – Get the maximum size of a window's client area.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GetWindowMaximumSize(SDL_Window *window, int *w, int *h);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd> 
<dt><i>w</i></dt> 
<dd>a pointer filled in with the maximum width of the window, may be NULL.</dd> 
<dt><i>h</i></dt> 
<dd>a pointer filled in with the maximum height of the window, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowMinimumSize</b>(3), <b>SDL_SetWindowMaximumSize</b>(3)</p>
