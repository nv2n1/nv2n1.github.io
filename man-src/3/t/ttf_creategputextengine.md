---
title: "TTF_CreateGPUTextEngine(3)"
name: "ttf_creategputextengine"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_creategputextengine/"
description: "TTF_CreateGPUTextEngine – Create a text engine for drawing text with the SDL GPU API."
---

<p>TTF_CreateGPUTextEngine – Create a text engine for drawing text with the SDL GPU API.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_TextEngine * TTF_CreateGPUTextEngine(SDL_GPUDevice *device);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>the SDL_GPUDevice to use for creating textures and drawing text.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_TextEngine</b> <br/> *) Returns a</p>
<p><b>TTF_TextEngine</b> <br/> object or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the device.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_CreateGPUTextEngineWithProperties</b>(3), <b>•</b>(3), <b>TTF_DestroyGPUTextEngine</b>(3), <b>•</b>(3), <b>TTF_GetGPUTextDrawData</b>(3)</p>
