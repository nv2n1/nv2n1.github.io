---
title: "SDL_GPUSupportsProperties(3)"
name: "sdl_gpusupportsproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpusupportsproperties/"
description: "SDL_GPUSupportsProperties – Checks for GPU runtime support."
---

<p>SDL_GPUSupportsProperties – Checks for GPU runtime support.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_GPUSupportsProperties(
    SDL_PropertiesID props);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if supported, false otherwise.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUDeviceWithProperties</b>(3)</p>
