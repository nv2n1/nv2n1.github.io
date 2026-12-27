---
title: "SDL_GPURenderPass(3)"
name: "sdl_gpurenderpass"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpurenderpass/"
description: "SDL_GPURenderPass – An opaque handle representing a render pass."
---

<p>SDL_GPURenderPass – An opaque handle representing a render pass.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPURenderPass SDL_GPURenderPass;</code></pre><h2>DESCRIPTION</h2>
<p>This handle is transient and should not be held or referenced after <b>SDL_EndGPURenderPass</b> is called.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BeginGPURenderPass</b>(3), <b>SDL_EndGPURenderPass</b>(3)</p>
