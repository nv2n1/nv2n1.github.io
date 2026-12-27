---
title: "SDL_PackedOrder(3)"
name: "sdl_packedorder"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_packedorder/"
description: "SDL_PackedOrder – Packed component order, high bit -> low bit."
---

<p>SDL_PackedOrder – Packed component order, high bit -&gt; low bit.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
typedef enum SDL_PackedOrder
{
    SDL_PACKEDORDER_NONE,
    SDL_PACKEDORDER_XRGB,
    SDL_PACKEDORDER_RGBX,
    SDL_PACKEDORDER_ARGB,
    SDL_PACKEDORDER_RGBA,
    SDL_PACKEDORDER_XBGR,
    SDL_PACKEDORDER_BGRX,
    SDL_PACKEDORDER_ABGR,
    SDL_PACKEDORDER_BGRA
} SDL_PackedOrder;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
