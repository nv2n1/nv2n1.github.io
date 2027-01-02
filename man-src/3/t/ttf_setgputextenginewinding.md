---
title: "TTF_SetGPUTextEngineWinding(3)"
name: "ttf_setgputextenginewinding"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_setgputextenginewinding/"
description: "TTF_SetGPUTextEngineWinding – Sets the winding order of the vertices returned by TTF_GetGPUTextDrawData for a particular GPU text engine."
---

<p>TTF_SetGPUTextEngineWinding – Sets the winding order of the vertices returned by <b>TTF_GetGPUTextDrawData</b> <br/> for a particular GPU text engine.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_SetGPUTextEngineWinding(TTF_TextEngine *engine, TTF_GPUTextEngineWinding winding);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>engine</i></dt> 
<dd>a <b>TTF_TextEngine</b> <br/> object created with <b>TTF_CreateGPUTextEngine</b> ().</dd> 
<dt><i>winding</i></dt> 
<dd>the new winding order option.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the engine.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetGPUTextEngineWinding</b>(3)</p>
