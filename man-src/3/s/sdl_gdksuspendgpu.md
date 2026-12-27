---
title: "SDL_GDKSuspendGPU(3)"
name: "sdl_gdksuspendgpu"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gdksuspendgpu/"
description: "SDL_GDKSuspendGPU – Call this to suspend GPU operation on Xbox when you receive the SDL_EVENT_DID_ENTER_BACKGROUND event."
---

<p>SDL_GDKSuspendGPU – Call this to suspend GPU operation on Xbox when you receive the <b>SDL_EVENT_DID_ENTER_BACKGROUND</b> event.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_GDKSuspendGPU(SDL_GPUDevice *device);</code></pre><h2>DESCRIPTION</h2>
<p>Do NOT call any <b>SDL_GPU</b> functions after calling this function! This must also be called before calling <b>SDL_GDKSuspendComplete</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddEventWatch</b>(3)</p>
