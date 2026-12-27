---
title: "SDL_Vertex(3)"
name: "sdl_vertex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_vertex/"
description: "SDL_Vertex – Vertex structure."
---

<p>SDL_Vertex – Vertex structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
typedef struct SDL_Vertex
{
    SDL_FPoint position;        /**&lt; Vertex position, in SDL_Renderer coordinates  */
    SDL_FColor color;           /**&lt; Vertex color */
    SDL_FPoint tex_coord;       /**&lt; Normalized texture coordinates, if needed */
} SDL_Vertex;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
