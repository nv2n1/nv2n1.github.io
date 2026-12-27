---
title: "SDL_FlipMode(3)"
name: "sdl_flipmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_flipmode/"
description: "SDL_FlipMode – The flip mode."
---

<p>SDL_FlipMode – The flip mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
typedef enum SDL_FlipMode
{
    SDL_FLIP_NONE,                                                                  /**&lt; Do not flip */
    SDL_FLIP_HORIZONTAL,                                                            /**&lt; flip horizontally */
    SDL_FLIP_VERTICAL,                                                              /**&lt; flip vertically */
    SDL_FLIP_HORIZONTAL_AND_VERTICAL = (SDL_FLIP_HORIZONTAL | SDL_FLIP_VERTICAL)    /**&lt; flip horizontally and vertically (not a diagonal flip) */
} SDL_FlipMode;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
