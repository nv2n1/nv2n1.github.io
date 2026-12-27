---
title: "SDL_GetWindowPixelDensity(3)"
name: "sdl_getwindowpixeldensity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowpixeldensity/"
description: "SDL_GetWindowPixelDensity – Get the pixel density of a window."
---

<p>SDL_GetWindowPixelDensity – Get the pixel density of a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
float SDL_GetWindowPixelDensity(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>This is a ratio of pixel size to window size. For example, if the window is 1920x1080 and it has a high density back buffer of 3840x2160 pixels, it would have a pixel density of 2.0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the pixel density or 0.0f on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowDisplayScale</b>(3)</p>
