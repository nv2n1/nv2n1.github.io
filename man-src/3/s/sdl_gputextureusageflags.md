---
title: "SDL_GPUTextureUsageFlags(3)"
name: "sdl_gputextureusageflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputextureusageflags/"
description: "SDL_GPUTextureUsageFlags – Specifies how a texture is intended to be used by the client."
---

<p>SDL_GPUTextureUsageFlags – Specifies how a texture is intended to be used by the client.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef Uint32 SDL_GPUTextureUsageFlags;
#define SDL_GPU_TEXTUREUSAGE_SAMPLER                                 (1u &lt;&lt; 0) /**&lt; Texture supports sampling. */
#define SDL_GPU_TEXTUREUSAGE_COLOR_TARGET                            (1u &lt;&lt; 1) /**&lt; Texture is a color render target. */
#define SDL_GPU_TEXTUREUSAGE_DEPTH_STENCIL_TARGET                    (1u &lt;&lt; 2) /**&lt; Texture is a depth stencil target. */
#define SDL_GPU_TEXTUREUSAGE_GRAPHICS_STORAGE_READ                   (1u &lt;&lt; 3) /**&lt; Texture supports storage reads in graphics stages. */
#define SDL_GPU_TEXTUREUSAGE_COMPUTE_STORAGE_READ                    (1u &lt;&lt; 4) /**&lt; Texture supports storage reads in the compute stage. */
#define SDL_GPU_TEXTUREUSAGE_COMPUTE_STORAGE_WRITE                   (1u &lt;&lt; 5) /**&lt; Texture supports storage writes in the compute stage. */
#define SDL_GPU_TEXTUREUSAGE_COMPUTE_STORAGE_SIMULTANEOUS_READ_WRITE (1u &lt;&lt; 6) /**&lt; Texture supports reads and writes in the same compute shader. This is NOT equivalent to READ | WRITE. */</code></pre><h2>DESCRIPTION</h2>
<p>A texture must have at least one usage flag. Note that combining SAMPLER with STORAGE_READ flags is invalid.</p>
<p>With regards to compute storage usage, READ | WRITE means that you can have shader A that only writes into the texture and shader B that only reads from the texture and bind the same texture to either shader respectively. SIMULTANEOUS means that you can do reads and writes within the same shader or compute pass. It also implies that atomic ops can be used, since those are read-modify-write operations. If you use SIMULTANEOUS, you are responsible for avoiding data races, as there is no data synchronization within a compute pass. Note that SIMULTANEOUS usage is only supported by a limited number of texture formats.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUTexture</b>(3)</p>
