---
title: "SDL_GetGPUDriver(3)"
name: "sdl_getgpudriver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgpudriver/"
description: "SDL_GetGPUDriver – Get the name of a built in GPU driver."
---

<p>SDL_GetGPUDriver – Get the name of a built in GPU driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
const char * SDL_GetGPUDriver(int index);</code></pre><h2>DESCRIPTION</h2>
<p>The GPU drivers are presented in the order in which they are normally checked during initialization.</p>
<p>The names of drivers are all simple, low-ASCII identifiers, like &quot;vulkan&quot;, &quot;metal&quot; or &quot;direct3d12&quot;. These never have Unicode characters, and are not meant to be proper names.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>index</i></dt> 
<dd>the index of a GPU driver.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the GPU driver with the given <b>index</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetNumGPUDrivers</b>(3)</p>
