---
title: "SDL_UpdateTexture(3)"
name: "sdl_updatetexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_updatetexture/"
description: "SDL_UpdateTexture – Update the given texture rectangle with new pixel data."
---

<p>SDL_UpdateTexture – Update the given texture rectangle with new pixel data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_UpdateTexture(SDL_Texture *texture, const SDL_Rect *rect, const void *pixels, int pitch);</code></pre><h2>DESCRIPTION</h2>
<p>The pixel data must be in the pixel format of the texture, which can be queried using the <b>SDL_PROP_TEXTURE_FORMAT_NUMBER</b> property.</p>
<p>This is a fairly slow function, intended for use with static textures that do not change often.</p>
<p>If the texture is intended to be updated often, it is preferred to create the texture as streaming and use the locking functions referenced below. While this function will work with streaming textures, for optimization reasons you may not get the pixels back if you lock the texture afterward.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to update.</dd> 
<dt><i>rect</i></dt> 
<dd>an <b>SDL_Rect</b> structure representing the area to update, or NULL to update the entire texture.</dd> 
<dt><i>pixels</i></dt> 
<dd>the raw pixel data in the format of the texture.</dd> 
<dt><i>pitch</i></dt> 
<dd>the number of bytes in a row of pixel data, including padding between lines.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LockTexture</b>(3), <b>SDL_UnlockTexture</b>(3), <b>SDL_UpdateNVTexture</b>(3), <b>SDL_UpdateYUVTexture</b>(3)</p>
