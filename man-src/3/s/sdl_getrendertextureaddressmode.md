---
title: "SDL_GetRenderTextureAddressMode(3)"
name: "sdl_getrendertextureaddressmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrendertextureaddressmode/"
description: "SDL_GetRenderTextureAddressMode – Get the texture addressing mode used in SDL_RenderGeometry()."
---

<p>SDL_GetRenderTextureAddressMode – Get the texture addressing mode used in <b>SDL_RenderGeometry</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetRenderTextureAddressMode(SDL_Renderer *renderer, SDL_TextureAddressMode *u_mode, SDL_TextureAddressMode *v_mode);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>u_mode</i></dt> 
<dd>a pointer filled in with the <b>SDL_TextureAddressMode</b> to use for horizontal texture coordinates in <b>SDL_RenderGeometry</b>(), may be NULL.</dd> 
<dt><i>v_mode</i></dt> 
<dd>a pointer filled in with the <b>SDL_TextureAddressMode</b> to use for vertical texture coordinates in <b>SDL_RenderGeometry</b>(), may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetRenderTextureAddressMode</b>(3)</p>
