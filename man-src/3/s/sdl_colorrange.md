---
title: "SDL_ColorRange(3)"
name: "sdl_colorrange"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_colorrange/"
description: "SDL_ColorRange – Colorspace color range, as described by https://www.itu.int/rec/R-REC-BT.2100-2-201807-I/en"
---

<p>SDL_ColorRange – Colorspace color range, as described by https://www.itu.int/rec/R-REC-BT.2100-2-201807-I/en</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
typedef enum SDL_ColorRange
{
    SDL_COLOR_RANGE_UNKNOWN = 0,
    SDL_COLOR_RANGE_LIMITED = 1, /**&lt; Narrow range, e.g. 16-235 for 8-bit RGB and luma, and 16-240 for 8-bit chroma */
    SDL_COLOR_RANGE_FULL = 2    /**&lt; Full range, e.g. 0-255 for 8-bit RGB and luma, and 1-255 for 8-bit chroma */
} SDL_ColorRange;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
