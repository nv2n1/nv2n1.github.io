---
title: "SDL_RenderTexture(3)"
name: "sdl_rendertexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rendertexture/"
description: "SDL_RenderTexture – Copy a portion of the texture to the current rendering target at subpixel precision."
---

<p>SDL_RenderTexture – Copy a portion of the texture to the current rendering target at subpixel precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderTexture(SDL_Renderer *renderer, SDL_Texture *texture, const SDL_FRect *srcrect, const SDL_FRect *dstrect);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer which should copy parts of a texture.</dd> 
<dt><i>texture</i></dt> 
<dd>the source texture.</dd> 
<dt><i>srcrect</i></dt> 
<dd>a pointer to the source rectangle, or NULL for the entire texture.</dd> 
<dt><i>dstrect</i></dt> 
<dd>a pointer to the destination rectangle, or NULL for the entire rendering target.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderTextureRotated</b>(3), <b>SDL_RenderTextureTiled</b>(3)</p>
