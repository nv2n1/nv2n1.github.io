---
title: "SDL_Texture(3)"
name: "sdl_texture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_texture/"
description: "SDL_Texture – An efficient driver-specific representation of pixel data"
---

<p>SDL_Texture – An efficient driver-specific representation of pixel data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
struct SDL_Texture
{
    SDL_PixelFormat format;     /**&lt; The format of the texture, read-only */
    int w;                      /**&lt; The width of the texture, read-only. */
    int h;                      /**&lt; The height of the texture, read-only. */
    int refcount;               /**&lt; Application reference count, used when freeing texture */
};</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateTexture</b>(3), <b>SDL_CreateTextureFromSurface</b>(3), <b>SDL_CreateTextureWithProperties</b>(3), <b>SDL_DestroyTexture</b>(3)</p>
