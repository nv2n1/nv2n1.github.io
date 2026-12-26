---
title: "sdl_palette(3)"
name: "sdl_palette"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_palette/"
description: "SDL_Palette – A set of indexed colors representing a palette."
---

<p>SDL_Palette – A set of indexed colors representing a palette.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
typedef struct SDL_Palette
{
    int ncolors;        /**&lt; number of elements in `colors`. */
    SDL_Color *colors;  /**&lt; an array of colors, `ncolors` long. */
    Uint32 version;     /**&lt; internal use only, do not touch. */
    int refcount;       /**&lt; internal use only, do not touch. */
} SDL_Palette;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetPaletteColors</b>(3)</p>
