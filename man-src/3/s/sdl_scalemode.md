---
title: "SDL_ScaleMode(3)"
name: "sdl_scalemode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_scalemode/"
description: "SDL_ScaleMode – The scaling mode."
---

<p>SDL_ScaleMode – The scaling mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
typedef enum SDL_ScaleMode
{
    SDL_SCALEMODE_INVALID = -1,
    SDL_SCALEMODE_NEAREST,  /**&lt; nearest pixel sampling */
    SDL_SCALEMODE_LINEAR,   /**&lt; linear filtering */
    SDL_SCALEMODE_PIXELART  /**&lt; nearest pixel sampling with improved scaling for pixel art, available since SDL 3.4.0 */
} SDL_ScaleMode;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
