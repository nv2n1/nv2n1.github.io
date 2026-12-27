---
title: "SDL_SetTextureScaleMode(3)"
name: "sdl_settexturescalemode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settexturescalemode/"
description: "SDL_SetTextureScaleMode – Set the scale mode used for texture scale operations."
---

<p>SDL_SetTextureScaleMode – Set the scale mode used for texture scale operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetTextureScaleMode(SDL_Texture *texture, SDL_ScaleMode scaleMode);</code></pre><h2>DESCRIPTION</h2>
<p>The default texture scale mode is <b>SDL_SCALEMODE_LINEAR</b>.</p>
<p>If the scale mode is not supported, the closest supported mode is chosen.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to update.</dd> 
<dt><i>scaleMode</i></dt> 
<dd>the <b>SDL_ScaleMode</b> to use for texture scaling.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTextureScaleMode</b>(3)</p>
