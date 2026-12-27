---
title: "SDL_SetWindowOpacity(3)"
name: "sdl_setwindowopacity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowopacity/"
description: "SDL_SetWindowOpacity – Set the opacity for a window."
---

<p>SDL_SetWindowOpacity – Set the opacity for a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowOpacity(SDL_Window *window, float opacity);</code></pre><h2>DESCRIPTION</h2>
<p>The parameter <b>opacity</b> will be clamped internally between 0.0f (transparent) and 1.0f (opaque).</p>
<p>This function also returns false if setting the opacity isn't supported.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window which will be made transparent or opaque.</dd> 
<dt><i>opacity</i></dt> 
<dd>the opacity value (0.0f - transparent, 1.0f - opaque).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowOpacity</b>(3)</p>
