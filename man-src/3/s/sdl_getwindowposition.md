---
title: "SDL_GetWindowPosition(3)"
name: "sdl_getwindowposition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowposition/"
description: "SDL_GetWindowPosition – Get the position of a window."
---

<p>SDL_GetWindowPosition – Get the position of a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GetWindowPosition(SDL_Window *window, int *x, int *y);</code></pre><h2>DESCRIPTION</h2>
<p>This is the current position of the window as last reported by the windowing system.</p>
<p>If you do not need the value for one of the positions a NULL may be passed in the <b>x</b> or <b>y</b> parameter.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd> 
<dt><i>x</i></dt> 
<dd>a pointer filled in with the x position of the window, may be NULL.</dd> 
<dt><i>y</i></dt> 
<dd>a pointer filled in with the y position of the window, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowPosition</b>(3)</p>
