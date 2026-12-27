---
title: "SDL_GPUBufferUsageFlags(3)"
name: "sdl_gpubufferusageflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpubufferusageflags/"
description: "SDL_GPUBufferUsageFlags – Specifies how a buffer is intended to be used by the client."
---

<p>SDL_GPUBufferUsageFlags – Specifies how a buffer is intended to be used by the client.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef Uint32 SDL_GPUBufferUsageFlags;
#define SDL_GPU_BUFFERUSAGE_VERTEX                                  (1u &lt;&lt; 0) /**&lt; Buffer is a vertex buffer. */
#define SDL_GPU_BUFFERUSAGE_INDEX                                   (1u &lt;&lt; 1) /**&lt; Buffer is an index buffer. */
#define SDL_GPU_BUFFERUSAGE_INDIRECT                                (1u &lt;&lt; 2) /**&lt; Buffer is an indirect buffer. */
#define SDL_GPU_BUFFERUSAGE_GRAPHICS_STORAGE_READ                   (1u &lt;&lt; 3) /**&lt; Buffer supports storage reads in graphics stages. */
#define SDL_GPU_BUFFERUSAGE_COMPUTE_STORAGE_READ                    (1u &lt;&lt; 4) /**&lt; Buffer supports storage reads in the compute stage. */
#define SDL_GPU_BUFFERUSAGE_COMPUTE_STORAGE_WRITE                   (1u &lt;&lt; 5) /**&lt; Buffer supports storage writes in the compute stage. */</code></pre><h2>DESCRIPTION</h2>
<p>A buffer must have at least one usage flag.</p>
<p>If a buffer has multiple read usages, this may lead to a performance penalty due to more conservative memory barriers, but it also may not necessarily affect the performance.</p>
<p>Unlike textures, READ | WRITE can be used for simultaneous read-write usage. The same data synchronization concerns as textures apply.</p>
<p>If you use a STORAGE flag, the data in the buffer must respect std140 layout conventions. In practical terms this means you must ensure that vec3 and vec4 fields are 16-byte aligned.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUBuffer</b>(3)</p>
