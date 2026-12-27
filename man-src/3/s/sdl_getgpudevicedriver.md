---
title: "SDL_GetGPUDeviceDriver(3)"
name: "sdl_getgpudevicedriver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgpudevicedriver/"
description: "SDL_GetGPUDeviceDriver – Returns the name of the backend used to create this GPU context."
---

<p>SDL_GetGPUDeviceDriver – Returns the name of the backend used to create this GPU context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
const char * SDL_GetGPUDeviceDriver(SDL_GPUDevice *device);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the device's driver, or NULL on error.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
