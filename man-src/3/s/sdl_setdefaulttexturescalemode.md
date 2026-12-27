---
title: "SDL_SetDefaultTextureScaleMode(3)"
name: "sdl_setdefaulttexturescalemode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setdefaulttexturescalemode/"
description: "SDL_SetDefaultTextureScaleMode – Set default scale mode for new textures for given renderer."
---

<p>SDL_SetDefaultTextureScaleMode – Set default scale mode for new textures for given renderer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetDefaultTextureScaleMode(SDL_Renderer *renderer, SDL_ScaleMode scale_mode);</code></pre><h2>DESCRIPTION</h2>
<p>When a renderer is created, scale_mode defaults to <b>SDL_SCALEMODE_LINEAR</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer to update.</dd> 
<dt><i>scale_mode</i></dt> 
<dd>the scale mode to change to for new textures.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDefaultTextureScaleMode</b>(3)</p>
