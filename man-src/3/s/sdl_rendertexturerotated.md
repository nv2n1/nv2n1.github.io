---
title: "SDL_RenderTextureRotated(3)"
name: "sdl_rendertexturerotated"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rendertexturerotated/"
description: "SDL_RenderTextureRotated – Copy a portion of the source texture to the current rendering target, with rotation and flipping, at subpixel precision."
---

<p>SDL_RenderTextureRotated – Copy a portion of the source texture to the current rendering target, with rotation and flipping, at subpixel precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderTextureRotated(SDL_Renderer *renderer, SDL_Texture *texture,
                         const SDL_FRect *srcrect, const SDL_FRect *dstrect,
                         double angle, const SDL_FPoint *center,
                         SDL_FlipMode flip);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer which should copy parts of a texture.</dd> 
<dt><i>texture</i></dt> 
<dd>the source texture.</dd> 
<dt><i>srcrect</i></dt> 
<dd>a pointer to the source rectangle, or NULL for the entire texture.</dd> 
<dt><i>dstrect</i></dt> 
<dd>a pointer to the destination rectangle, or NULL for the entire rendering target.</dd> 
<dt><i>angle</i></dt> 
<dd>an angle in degrees that indicates the rotation that will be applied to dstrect, rotating it in a clockwise direction.</dd> 
<dt><i>center</i></dt> 
<dd>a pointer to a point indicating the point around which dstrect will be rotated (if NULL, rotation will be done around dstrect.w/2, dstrect.h/2).</dd> 
<dt><i>flip</i></dt> 
<dd>an <b>SDL_FlipMode</b> value stating which flipping actions should be performed on the texture.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderTexture</b>(3)</p>
