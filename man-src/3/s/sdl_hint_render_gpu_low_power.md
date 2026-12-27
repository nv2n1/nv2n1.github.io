---
title: "SDL_HINT_RENDER_GPU_LOW_POWER(3)"
name: "sdl_hint_render_gpu_low_power"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_render_gpu_low_power/"
description: "SDL_HINT_RENDER_GPU_LOW_POWER – A variable controlling whether to prefer a low-power GPU on multi-GPU systems."
---

<p>SDL_HINT_RENDER_GPU_LOW_POWER – A variable controlling whether to prefer a low-power GPU on multi-GPU systems.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_RENDER_GPU_LOW_POWER "SDL_RENDER_GPU_LOW_POWER"</code></pre><h2>DESCRIPTION</h2>
<p>This variable can be set to the following values:</p>
<p>• &quot;0&quot;: Prefer high-performance GPU (default)</p>
<p>• &quot;1&quot;: Prefer low-power GPU</p>
<p>This hint should be set before creating a renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
