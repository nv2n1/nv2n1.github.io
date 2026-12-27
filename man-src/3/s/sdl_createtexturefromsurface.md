---
title: "SDL_CreateTextureFromSurface(3)"
name: "sdl_createtexturefromsurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createtexturefromsurface/"
description: "SDL_CreateTextureFromSurface – Create a texture from an existing surface."
---

<p>SDL_CreateTextureFromSurface – Create a texture from an existing surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Texture * SDL_CreateTextureFromSurface(SDL_Renderer *renderer, SDL_Surface *surface);</code></pre><h2>DESCRIPTION</h2>
<p>The surface is not modified or freed by this function.</p>
<p>The <b>SDL_TextureAccess</b> hint for the created texture is <b>SDL_TEXTUREACCESS_STATIC</b>.</p>
<p>The pixel format of the created texture may be different from the pixel format of the surface, and can be queried using the <b>SDL_PROP_TEXTURE_FORMAT_NUMBER</b> property.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure containing pixel data used to fill the texture.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the created texture or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateTexture</b>(3), <b>SDL_CreateTextureWithProperties</b>(3), <b>SDL_DestroyTexture</b>(3)</p>
