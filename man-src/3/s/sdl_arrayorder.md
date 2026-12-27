---
title: "SDL_ArrayOrder(3)"
name: "sdl_arrayorder"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_arrayorder/"
description: "SDL_ArrayOrder – Array component order, low byte -> high byte."
---

<p>SDL_ArrayOrder – Array component order, low byte -&gt; high byte.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
typedef enum SDL_ArrayOrder
{
    SDL_ARRAYORDER_NONE,
    SDL_ARRAYORDER_RGB,
    SDL_ARRAYORDER_RGBA,
    SDL_ARRAYORDER_ARGB,
    SDL_ARRAYORDER_BGR,
    SDL_ARRAYORDER_BGRA,
    SDL_ARRAYORDER_ABGR
} SDL_ArrayOrder;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
