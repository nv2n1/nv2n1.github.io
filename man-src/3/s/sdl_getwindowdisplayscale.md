---
title: "SDL_GetWindowDisplayScale(3)"
name: "sdl_getwindowdisplayscale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowdisplayscale/"
description: "SDL_GetWindowDisplayScale – Get the content display scale relative to a window's pixel size."
---

<p>SDL_GetWindowDisplayScale – Get the content display scale relative to a window's pixel size.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
float SDL_GetWindowDisplayScale(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>This is a combination of the window pixel density and the display content scale, and is the expected scale for displaying content in this window. For example, if a 3840x2160 window had a display scale of 2.0, the user expects the content to take twice as many pixels and be the same physical size as if it were being displayed in a 1920x1080 window with a display scale of 1.0.</p>
<p>Conceptually this value corresponds to the scale display setting, and is updated when that setting is changed, or the window moves to a display with a different scale setting.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the display scale, or 0.0f on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
