---
title: "SDL_TextureAccess(3)"
name: "sdl_textureaccess"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_textureaccess/"
description: "SDL_TextureAccess – The access pattern allowed for a texture."
---

<p>SDL_TextureAccess – The access pattern allowed for a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
typedef enum SDL_TextureAccess
{
    SDL_TEXTUREACCESS_STATIC,    /**&lt; Changes rarely, not lockable */
    SDL_TEXTUREACCESS_STREAMING, /**&lt; Changes frequently, lockable */
    SDL_TEXTUREACCESS_TARGET     /**&lt; Texture can be used as a render target */
} SDL_TextureAccess;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
