---
title: "SDL_SetRenderDrawBlendMode(3)"
name: "sdl_setrenderdrawblendmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setrenderdrawblendmode/"
description: "SDL_SetRenderDrawBlendMode – Set the blend mode used for drawing operations (Fill and Line)."
---

<p>SDL_SetRenderDrawBlendMode – Set the blend mode used for drawing operations (Fill and Line).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetRenderDrawBlendMode(SDL_Renderer *renderer, SDL_BlendMode blendMode);</code></pre><h2>DESCRIPTION</h2>
<p>If the blend mode is not supported, the closest supported mode is chosen.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>blendMode</i></dt> 
<dd>the <b>SDL_BlendMode</b> to use for blending.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderDrawBlendMode</b>(3)</p>
