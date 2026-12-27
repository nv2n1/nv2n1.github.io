---
title: "SDL_HINT_GPU_DRIVER(3)"
name: "sdl_hint_gpu_driver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_gpu_driver/"
description: "SDL_HINT_GPU_DRIVER – A variable that specifies a GPU backend to use."
---

<p>SDL_HINT_GPU_DRIVER – A variable that specifies a GPU backend to use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_GPU_DRIVER "SDL_GPU_DRIVER"</code></pre><h2>DESCRIPTION</h2>
<p>By default, SDL will try all available GPU backends in a reasonable order until it finds one that can work, but this hint allows the app or user to force a specific target, such as &quot;direct3d12&quot; if, say, your hardware supports Vulkan but you want to try using D3D12 instead.</p>
<p>This hint should be set before any GPU functions are called.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
