---
title: "SDL_RenderTextureAffine(3)"
name: "sdl_rendertextureaffine"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rendertextureaffine/"
description: "SDL_RenderTextureAffine – Copy a portion of the source texture to the current rendering target, with affine transform, at subpixel precision."
---

<p>SDL_RenderTextureAffine – Copy a portion of the source texture to the current rendering target, with affine transform, at subpixel precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderTextureAffine(SDL_Renderer *renderer, SDL_Texture *texture,
                         const SDL_FRect *srcrect, const SDL_FPoint *origin,
                         const SDL_FPoint *right, const SDL_FPoint *down);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer which should copy parts of a texture.</dd> 
<dt><i>texture</i></dt> 
<dd>the source texture.</dd> 
<dt><i>srcrect</i></dt> 
<dd>a pointer to the source rectangle, or NULL for the entire texture.</dd> 
<dt><i>origin</i></dt> 
<dd>a pointer to a point indicating where the top-left corner of srcrect should be mapped to, or NULL for the rendering target's origin.</dd> 
<dt><i>right</i></dt> 
<dd>a pointer to a point indicating where the top-right corner of srcrect should be mapped to, or NULL for the rendering target's top-right corner.</dd> 
<dt><i>down</i></dt> 
<dd>a pointer to a point indicating where the bottom-left corner of srcrect should be mapped to, or NULL for the rendering target's bottom-left corner.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>You may only call this function from the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderTexture</b>(3)</p>
