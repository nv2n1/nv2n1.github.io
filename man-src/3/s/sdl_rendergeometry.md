---
title: "SDL_RenderGeometry(3)"
name: "sdl_rendergeometry"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rendergeometry/"
description: "SDL_RenderGeometry – Render a list of triangles, optionally using a texture and indices into the vertex array Color and alpha modulation is done per vertex (SDL_SetTextureColorMod and SDL_SetTextureAlphaMod are ignored)."
---

<p>SDL_RenderGeometry – Render a list of triangles, optionally using a texture and indices into the vertex array Color and alpha modulation is done per vertex <b></b>(<b>SDL_SetTextureColorMod</b> and <b>SDL_SetTextureAlphaMod</b> are ignored).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderGeometry(SDL_Renderer *renderer,
                   SDL_Texture *texture,
                   const SDL_Vertex *vertices, int num_vertices,
                   const int *indices, int num_indices);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>texture</i></dt> 
<dd>(optional) The SDL texture to use.</dd> 
<dt><i>vertices</i></dt> 
<dd>vertices.</dd> 
<dt><i>num_vertices</i></dt> 
<dd>number of vertices.</dd> 
<dt><i>indices</i></dt> 
<dd>(optional) An array of integer indices into the 'vertices' array, if NULL all vertices will be rendered in sequential order.</dd> 
<dt><i>num_indices</i></dt> 
<dd>number of indices.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderGeometryRaw</b>(3), <b>SDL_SetRenderTextureAddressMode</b>(3)</p>
