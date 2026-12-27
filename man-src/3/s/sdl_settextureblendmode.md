---
title: "SDL_SetTextureBlendMode(3)"
name: "sdl_settextureblendmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settextureblendmode/"
description: "SDL_SetTextureBlendMode – Set the blend mode for a texture, used by SDL_RenderTexture()."
---

<p>SDL_SetTextureBlendMode – Set the blend mode for a texture, used by <b>SDL_RenderTexture</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetTextureBlendMode(SDL_Texture *texture, SDL_BlendMode blendMode);</code></pre><h2>DESCRIPTION</h2>
<p>If the blend mode is not supported, the closest supported mode is chosen and this function returns false.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to update.</dd> 
<dt><i>blendMode</i></dt> 
<dd>the <b>SDL_BlendMode</b> to use for texture blending.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTextureBlendMode</b>(3)</p>
