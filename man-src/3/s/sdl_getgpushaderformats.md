---
title: "SDL_GetGPUShaderFormats(3)"
name: "sdl_getgpushaderformats"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgpushaderformats/"
description: "SDL_GetGPUShaderFormats – Returns the supported shader formats for this GPU context."
---

<p>SDL_GetGPUShaderFormats – Returns the supported shader formats for this GPU context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUShaderFormat SDL_GetGPUShaderFormats(SDL_GPUDevice *device);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a bitflag indicating which shader formats the driver is able to consume.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
