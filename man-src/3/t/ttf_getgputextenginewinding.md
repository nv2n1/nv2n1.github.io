---
title: "TTF_GetGPUTextEngineWinding(3)"
name: "ttf_getgputextenginewinding"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getgputextenginewinding/"
description: "TTF_GetGPUTextEngineWinding – Get the winding order of the vertices returned by TTF_GetGPUTextDrawData for a particular GPU text engine"
---

<p>TTF_GetGPUTextEngineWinding – Get the winding order of the vertices returned by <b>TTF_GetGPUTextDrawData</b> <br/> for a particular GPU text engine</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_GPUTextEngineWinding TTF_GetGPUTextEngineWinding(const TTF_TextEngine *engine);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>engine</i></dt> 
<dd>a <b>TTF_TextEngine</b> <br/> object created with <b>TTF_CreateGPUTextEngine</b> ().</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_GPUTextEngineWinding</b> ) Returns the winding order used by the GPU text engine or</p>
<p><b>TTF_GPU_TEXTENGINE_WINDING_INVALID</b> <br/> in case of error.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the engine.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetGPUTextEngineWinding</b>(3)</p>
