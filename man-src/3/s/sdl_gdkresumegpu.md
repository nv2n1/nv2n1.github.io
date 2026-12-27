---
title: "SDL_GDKResumeGPU(3)"
name: "sdl_gdkresumegpu"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gdkresumegpu/"
description: "SDL_GDKResumeGPU – Call this to resume GPU operation on Xbox when you receive the SDL_EVENT_WILL_ENTER_FOREGROUND event."
---

<p>SDL_GDKResumeGPU – Call this to resume GPU operation on Xbox when you receive the <b>SDL_EVENT_WILL_ENTER_FOREGROUND</b> event.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_GDKResumeGPU(SDL_GPUDevice *device);</code></pre><h2>DESCRIPTION</h2>
<p>When resuming, this function MUST be called before calling any other <b>SDL_GPU</b> functions.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddEventWatch</b>(3)</p>
