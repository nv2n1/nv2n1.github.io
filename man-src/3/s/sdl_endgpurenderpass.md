---
title: "SDL_EndGPURenderPass(3)"
name: "sdl_endgpurenderpass"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_endgpurenderpass/"
description: "SDL_EndGPURenderPass – Ends the given render pass."
---

<p>SDL_EndGPURenderPass – Ends the given render pass.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_EndGPURenderPass(
    SDL_GPURenderPass *render_pass);</code></pre><h2>DESCRIPTION</h2>
<p>All bound graphics state on the render pass command buffer is unset. The render pass handle is now invalid.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
