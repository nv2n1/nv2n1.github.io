---
title: "SDL_TextureAddressMode(3)"
name: "sdl_textureaddressmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_textureaddressmode/"
description: "SDL_TextureAddressMode – The addressing mode for a texture when used in SDL_RenderGeometry()."
---

<p>SDL_TextureAddressMode – The addressing mode for a texture when used in <b>SDL_RenderGeometry</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
typedef enum SDL_TextureAddressMode
{
    SDL_TEXTURE_ADDRESS_INVALID = -1,
    SDL_TEXTURE_ADDRESS_AUTO,   /**&lt; Wrapping is enabled if texture coordinates are outside [0, 1], this is the default */
    SDL_TEXTURE_ADDRESS_CLAMP,  /**&lt; Texture coordinates are clamped to the [0, 1] range */
    SDL_TEXTURE_ADDRESS_WRAP    /**&lt; The texture is repeated (tiled) */
} SDL_TextureAddressMode;</code></pre><h2>DESCRIPTION</h2>
<p>This affects how texture coordinates are interpreted outside of [0, 1]</p>
<p>Texture wrapping is always supported for power of two texture sizes, and is supported for other texture sizes if <b>SDL_PROP_RENDERER_TEXTURE_WRAPPING_BOOLEAN</b> is set to true.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.4.0.</p>
