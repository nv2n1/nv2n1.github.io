---
title: "SDL_SetSurfaceBlendMode(3)"
name: "sdl_setsurfaceblendmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setsurfaceblendmode/"
description: "SDL_SetSurfaceBlendMode – Set the blend mode used for blit operations."
---

<p>SDL_SetSurfaceBlendMode – Set the blend mode used for blit operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_SetSurfaceBlendMode(SDL_Surface *surface, SDL_BlendMode blendMode);</code></pre><h2>DESCRIPTION</h2>
<p>To copy a surface to another surface (or texture) without blending with the existing data, the blendmode of the SOURCE surface should be set to <b>SDL_BLENDMODE_NONE</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to update.</dd> 
<dt><i>blendMode</i></dt> 
<dd>the <b>SDL_BlendMode</b> to use for blit blending.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetSurfaceBlendMode</b>(3)</p>
