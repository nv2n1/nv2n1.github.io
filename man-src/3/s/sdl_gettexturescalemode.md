---
title: "SDL_GetTextureScaleMode(3)"
name: "sdl_gettexturescalemode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettexturescalemode/"
description: "SDL_GetTextureScaleMode – Get the scale mode used for texture scale operations."
---

<p>SDL_GetTextureScaleMode – Get the scale mode used for texture scale operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetTextureScaleMode(SDL_Texture *texture, SDL_ScaleMode *scaleMode);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to query.</dd> 
<dt><i>scaleMode</i></dt> 
<dd>a pointer filled in with the current scale mode.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetTextureScaleMode</b>(3)</p>
