---
title: "SDL_BitmapOrder(3)"
name: "sdl_bitmaporder"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bitmaporder/"
description: "SDL_BitmapOrder – Bitmap pixel order, high bit -> low bit."
---

<p>SDL_BitmapOrder – Bitmap pixel order, high bit -&gt; low bit.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
typedef enum SDL_BitmapOrder
{
    SDL_BITMAPORDER_NONE,
    SDL_BITMAPORDER_4321,
    SDL_BITMAPORDER_1234
} SDL_BitmapOrder;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
