---
title: "TTF_ImageType(3)"
name: "ttf_imagetype"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_imagetype/"
description: "TTF_ImageType – The type of data in a glyph image"
---

<p>TTF_ImageType – The type of data in a glyph image</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
typedef enum TTF_ImageType
{
    TTF_IMAGE_INVALID,
    TTF_IMAGE_ALPHA,    /**&lt; The color channels are white */
    TTF_IMAGE_COLOR,    /**&lt; The color channels have image data */
    TTF_IMAGE_SDF,      /**&lt; The alpha channel has signed distance field information */
} TTF_ImageType;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL_ttf 3.0.0.</p>
