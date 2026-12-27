---
title: "SDL_RenderGeometryRaw(3)"
name: "sdl_rendergeometryraw"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rendergeometryraw/"
description: "SDL_RenderGeometryRaw – Render a list of triangles, optionally using a texture and indices into the vertex arrays Color and alpha modulation is done per vertex (SDL_SetTextureColorMod and SDL_SetTextureAlphaMod are ignored)."
---

<p>SDL_RenderGeometryRaw – Render a list of triangles, optionally using a texture and indices into the vertex arrays Color and alpha modulation is done per vertex <b></b>(<b>SDL_SetTextureColorMod</b> and <b>SDL_SetTextureAlphaMod</b> are ignored).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderGeometryRaw(SDL_Renderer *renderer,
                   SDL_Texture *texture,
                   const float *xy, int xy_stride,
                   const SDL_FColor *color, int color_stride,
                   const float *uv, int uv_stride,
                   int num_vertices,
                   const void *indices, int num_indices, int size_indices);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>texture</i></dt> 
<dd>(optional) The SDL texture to use.</dd> 
<dt><i>xy</i></dt> 
<dd>vertex positions.</dd> 
<dt><i>xy_stride</i></dt> 
<dd>byte size to move from one element to the next element.</dd> 
<dt><i>color</i></dt> 
<dd>vertex colors (as <b>SDL_FColor</b>).  </dd> 
<dt><i>color_stride</i></dt> 
<dd>byte size to move from one element to the next element.</dd> 
<dt><i>uv</i></dt> 
<dd>vertex normalized texture coordinates.</dd> 
<dt><i>uv_stride</i></dt> 
<dd>byte size to move from one element to the next element.</dd> 
<dt><i>num_vertices</i></dt> 
<dd>number of vertices.</dd> 
<dt><i>indices</i></dt> 
<dd>(optional) An array of indices into the 'vertices' arrays, if NULL all vertices will be rendered in sequential order.</dd> 
<dt><i>num_indices</i></dt> 
<dd>number of indices.</dd> 
<dt><i>size_indices</i></dt> 
<dd>index size: 1 (byte), 2 (short), 4 (int).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderGeometry</b>(3), <b>SDL_SetRenderTextureAddressMode</b>(3)</p>
