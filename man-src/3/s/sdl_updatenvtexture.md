---
title: "SDL_UpdateNVTexture(3)"
name: "sdl_updatenvtexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_updatenvtexture/"
description: "SDL_UpdateNVTexture – Update a rectangle within a planar NV12 or NV21 texture with new pixels."
---

<p>SDL_UpdateNVTexture – Update a rectangle within a planar NV12 or NV21 texture with new pixels.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_UpdateNVTexture(SDL_Texture *texture,
                     const SDL_Rect *rect,
                     const Uint8 *Yplane, int Ypitch,
                     const Uint8 *UVplane, int UVpitch);</code></pre><h2>DESCRIPTION</h2>
<p>You can use <b>SDL_UpdateTexture</b>() as long as your pixel data is a contiguous block of NV12/21 planes in the proper order, but this function is available if your pixel data is not contiguous.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to update.</dd> 
<dt><i>rect</i></dt> 
<dd>a pointer to the rectangle of pixels to update, or NULL to update the entire texture.</dd> 
<dt><i>Yplane</i></dt> 
<dd>the raw pixel data for the Y plane.</dd> 
<dt><i>Ypitch</i></dt> 
<dd>the number of bytes between rows of pixel data for the Y plane.</dd> 
<dt><i>UVplane</i></dt> 
<dd>the raw pixel data for the UV plane.</dd> 
<dt><i>UVpitch</i></dt> 
<dd>the number of bytes between rows of pixel data for the UV plane.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UpdateTexture</b>(3), <b>SDL_UpdateYUVTexture</b>(3)</p>
