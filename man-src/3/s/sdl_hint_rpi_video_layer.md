---
title: "SDL_HINT_RPI_VIDEO_LAYER(3)"
name: "sdl_hint_rpi_video_layer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_rpi_video_layer/"
description: "SDL_HINT_RPI_VIDEO_LAYER – A variable controlling which Dispmanx layer to use on a Raspberry PI."
---

<p>SDL_HINT_RPI_VIDEO_LAYER – A variable controlling which Dispmanx layer to use on a Raspberry PI.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_RPI_VIDEO_LAYER "SDL_RPI_VIDEO_LAYER"</code></pre><h2>DESCRIPTION</h2>
<p>Also known as Z-order. The variable can take a negative or positive value. The default is 10000.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
