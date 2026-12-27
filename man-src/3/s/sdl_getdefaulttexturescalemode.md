---
title: "SDL_GetDefaultTextureScaleMode(3)"
name: "sdl_getdefaulttexturescalemode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdefaulttexturescalemode/"
description: "SDL_GetDefaultTextureScaleMode – Get default texture scale mode of the given renderer."
---

<p>SDL_GetDefaultTextureScaleMode – Get default texture scale mode of the given renderer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetDefaultTextureScaleMode(SDL_Renderer *renderer, SDL_ScaleMode *scale_mode);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer to get data from.</dd> 
<dt><i>scale_mode</i></dt> 
<dd>a <b>SDL_ScaleMode</b> filled with current default scale mode. See <b>SDL_SetDefaultTextureScaleMode</b>() for the meaning of the value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetDefaultTextureScaleMode</b>(3)</p>
