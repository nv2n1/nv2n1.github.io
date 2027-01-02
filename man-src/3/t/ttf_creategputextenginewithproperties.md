---
title: "TTF_CreateGPUTextEngineWithProperties(3)"
name: "ttf_creategputextenginewithproperties"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_creategputextenginewithproperties/"
description: "TTF_CreateGPUTextEngineWithProperties – Create a text engine for drawing text with the SDL GPU API, with the specified properties."
---

<p>TTF_CreateGPUTextEngineWithProperties – Create a text engine for drawing text with the SDL GPU API, with the specified properties.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_TextEngine * TTF_CreateGPUTextEngineWithProperties(SDL_PropertiesID props);
#define TTF_PROP_GPU_TEXT_ENGINE_DEVICE                   SDL_ttf.gpu_text_engine.create.device"
#define TTF_PROP_GPU_TEXT_ENGINE_ATLAS_TEXTURE_SIZE       SDL_ttf.gpu_text_engine.create.atlas_texture_size"</code></pre><h2>DESCRIPTION</h2>
<p>These are the supported properties:</p>

<p>• <b>TTF_PROP_GPU_TEXT_ENGINE_DEVICE</b> : the <br/> SDL_GPUDevice to use for creating textures and drawing text.</p>
<p>• <b>TTF_PROP_GPU_TEXT_ENGINE_ATLAS_TEXTURE_SIZE</b> : <br/> the size of the texture atlas</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_TextEngine</b> <br/> *) Returns a</p>
<p><b>TTF_TextEngine</b> <br/> object or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the device.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_CreateGPUTextEngine</b>(3), <b>•</b>(3), <b>TTF_DestroyGPUTextEngine</b>(3), <b>•</b>(3), <b>TTF_GetGPUTextDrawData</b>(3)</p>
