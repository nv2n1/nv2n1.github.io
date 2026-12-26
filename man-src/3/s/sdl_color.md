---
title: "sdl_color(3)"
name: "sdl_color"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_color/"
description: "SDL_Color – A structure that represents a color as RGBA components."
---

<p>SDL_Color – A structure that represents a color as RGBA components.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
typedef struct SDL_Color
{
    Uint8 r;
    Uint8 g;
    Uint8 b;
    Uint8 a;
} SDL_Color;</code></pre><h2>DESCRIPTION</h2>
<p>The bits of this structure can be directly reinterpreted as an integer-packed color which uses the <b>SDL_PIXELFORMAT_RGBA32</b> format <b></b>(<b>SDL_PIXELFORMAT_ABGR8888</b> on little-endian systems and <b>SDL_PIXELFORMAT_RGBA8888</b> on big-endian systems).</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
