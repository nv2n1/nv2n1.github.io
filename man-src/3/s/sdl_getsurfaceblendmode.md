---
title: "SDL_GetSurfaceBlendMode(3)"
name: "sdl_getsurfaceblendmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsurfaceblendmode/"
description: "SDL_GetSurfaceBlendMode – Get the blend mode used for blit operations."
---

<p>SDL_GetSurfaceBlendMode – Get the blend mode used for blit operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_GetSurfaceBlendMode(SDL_Surface *surface, SDL_BlendMode *blendMode);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to query.</dd> 
<dt><i>blendMode</i></dt> 
<dd>a pointer filled in with the current <b>SDL_BlendMode</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetSurfaceBlendMode</b>(3)</p>
