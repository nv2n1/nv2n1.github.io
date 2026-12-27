---
title: "SDL_FColor(3)"
name: "sdl_fcolor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_fcolor/"
description: "SDL_FColor – The bits of this structure can be directly reinterpreted as a float-packed color which uses the SDL_PIXELFORMAT_RGBA128_FLOAT format"
---

<p>SDL_FColor – The bits of this structure can be directly reinterpreted as a float-packed color which uses the <b>SDL_PIXELFORMAT_RGBA128_FLOAT</b> format</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
typedef struct SDL_FColor
{
    float r;
    float g;
    float b;
    float a;
} SDL_FColor;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
