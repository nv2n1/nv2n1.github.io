---
title: "SDL_GetWindowOpacity(3)"
name: "sdl_getwindowopacity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowopacity/"
description: "SDL_GetWindowOpacity – Get the opacity of a window."
---

<p>SDL_GetWindowOpacity – Get the opacity of a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
float SDL_GetWindowOpacity(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>If transparency isn't supported on this platform, opacity will be returned as 1.0f without error.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to get the current opacity value from.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the opacity, (0.0f - transparent, 1.0f - opaque), or -1.0f on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowOpacity</b>(3)</p>
