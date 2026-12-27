---
title: "SDL_CreateTexture(3)"
name: "sdl_createtexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createtexture/"
description: "SDL_CreateTexture – Create a texture for a rendering context."
---

<p>SDL_CreateTexture – Create a texture for a rendering context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Texture * SDL_CreateTexture(SDL_Renderer *renderer, SDL_PixelFormat format, SDL_TextureAccess access, int w, int h);</code></pre><h2>DESCRIPTION</h2>
<p>The contents of a texture when first created are not defined.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>format</i></dt> 
<dd>one of the enumerated values in <b>SDL_PixelFormat</b>.  </dd> 
<dt><i>access</i></dt> 
<dd>one of the enumerated values in <b>SDL_TextureAccess</b>.  </dd> 
<dt><i>w</i></dt> 
<dd>the width of the texture in pixels.</dd> 
<dt><i>h</i></dt> 
<dd>the height of the texture in pixels.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the created texture or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateTextureFromSurface</b>(3), <b>SDL_CreateTextureWithProperties</b>(3), <b>SDL_DestroyTexture</b>(3), <b>SDL_GetTextureSize</b>(3), <b>SDL_UpdateTexture</b>(3)</p>
