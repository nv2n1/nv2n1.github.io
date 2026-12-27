---
title: "SDL_GPUCopyPass(3)"
name: "sdl_gpucopypass"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpucopypass/"
description: "SDL_GPUCopyPass – An opaque handle representing a copy pass."
---

<p>SDL_GPUCopyPass – An opaque handle representing a copy pass.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUCopyPass SDL_GPUCopyPass;</code></pre><h2>DESCRIPTION</h2>
<p>This handle is transient and should not be held or referenced after <b>SDL_EndGPUCopyPass</b> is called.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BeginGPUCopyPass</b>(3), <b>SDL_EndGPUCopyPass</b>(3)</p>
