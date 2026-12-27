---
title: "SDL_HINT_RENDER_GPU_DEBUG(3)"
name: "sdl_hint_render_gpu_debug"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_render_gpu_debug/"
description: "SDL_HINT_RENDER_GPU_DEBUG – A variable controlling whether to create the GPU device in debug mode."
---

<p>SDL_HINT_RENDER_GPU_DEBUG – A variable controlling whether to create the GPU device in debug mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_RENDER_GPU_DEBUG "SDL_RENDER_GPU_DEBUG"</code></pre><h2>DESCRIPTION</h2>
<p>This variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable debug mode use (default)</p>
<p>• &quot;1&quot;: Enable debug mode use</p>
<p>This hint should be set before creating a renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
