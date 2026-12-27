---
title: "SDL_GetWindowAspectRatio(3)"
name: "sdl_getwindowaspectratio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowaspectratio/"
description: "SDL_GetWindowAspectRatio – Get the aspect ratio of a window's client area."
---

<p>SDL_GetWindowAspectRatio – Get the aspect ratio of a window's client area.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GetWindowAspectRatio(SDL_Window *window, float *min_aspect, float *max_aspect);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query the width and height from.</dd> 
<dt><i>min_aspect</i></dt> 
<dd>a pointer filled in with the minimum aspect ratio of the window, may be NULL.</dd> 
<dt><i>max_aspect</i></dt> 
<dd>a pointer filled in with the maximum aspect ratio of the window, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowAspectRatio</b>(3)</p>
