---
title: "SDL_GPUSupportsShaderFormats(3)"
name: "sdl_gpusupportsshaderformats"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpusupportsshaderformats/"
description: "SDL_GPUSupportsShaderFormats – Checks for GPU runtime support."
---

<p>SDL_GPUSupportsShaderFormats – Checks for GPU runtime support.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_GPUSupportsShaderFormats(
    SDL_GPUShaderFormat format_flags,
    const char *name);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>format_flags</i></dt> 
<dd>a bitflag indicating which shader formats the app is able to provide.</dd> 
<dt><i>name</i></dt> 
<dd>the preferred GPU driver, or NULL to let SDL pick the optimal driver.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if supported, false otherwise.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUDevice</b>(3)</p>
