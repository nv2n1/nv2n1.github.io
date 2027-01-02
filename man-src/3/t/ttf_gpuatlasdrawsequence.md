---
title: "TTF_GPUAtlasDrawSequence(3)"
name: "ttf_gpuatlasdrawsequence"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_gpuatlasdrawsequence/"
description: "TTF_GPUAtlasDrawSequence – Draw sequence returned by TTF_GetGPUTextDrawData"
---

<p>TTF_GPUAtlasDrawSequence – Draw sequence returned by <b>TTF_GetGPUTextDrawData</b></p>
 <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
typedef struct TTF_GPUAtlasDrawSequence
{
    SDL_GPUTexture *atlas_texture;          /**&lt; Texture atlas that stores the glyphs */
    SDL_FPoint *xy;                         /**&lt; An array of vertex positions */
    SDL_FPoint *uv;                         /**&lt; An array of normalized texture coordinates for each vertex */
    int num_vertices;                       /**&lt; Number of vertices */
    int *indices;                           /**&lt; An array of indices into the 'vertices' arrays */
    int num_indices;                        /**&lt; Number of indices */
    TTF_ImageType image_type;               /**&lt; The image type of this draw sequence */
    struct TTF_GPUAtlasDrawSequence *next;  /**&lt; The next sequence (will be NULL in case of the last sequence) */
} TTF_GPUAtlasDrawSequence;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetGPUTextDrawData</b>(3)</p>
