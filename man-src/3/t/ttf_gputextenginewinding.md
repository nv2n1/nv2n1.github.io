---
title: "TTF_GPUTextEngineWinding(3)"
name: "ttf_gputextenginewinding"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_gputextenginewinding/"
description: "TTF_GPUTextEngineWinding – The winding order of the vertices returned by TTF_GetGPUTextDrawData"
---

<p>TTF_GPUTextEngineWinding – The winding order of the vertices returned by <b>TTF_GetGPUTextDrawData</b></p>
 <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
typedef enum TTF_GPUTextEngineWinding
{
    TTF_GPU_TEXTENGINE_WINDING_INVALID = -1,
    TTF_GPU_TEXTENGINE_WINDING_CLOCKWISE,
    TTF_GPU_TEXTENGINE_WINDING_COUNTER_CLOCKWISE
} TTF_GPUTextEngineWinding;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL_ttf 3.0.0.</p>
