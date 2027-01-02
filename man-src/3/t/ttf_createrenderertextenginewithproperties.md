---
title: "TTF_CreateRendererTextEngineWithProperties(3)"
name: "ttf_createrenderertextenginewithproperties"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_createrenderertextenginewithproperties/"
description: "TTF_CreateRendererTextEngineWithProperties – Create a text engine for drawing text on an SDL renderer, with the specified properties."
---

<p>TTF_CreateRendererTextEngineWithProperties – Create a text engine for drawing text on an SDL renderer, with the specified properties.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_TextEngine * TTF_CreateRendererTextEngineWithProperties(SDL_PropertiesID props);
#define TTF_PROP_RENDERER_TEXT_ENGINE_RENDERER                 SDL_ttf.renderer_text_engine.create.renderer"
#define TTF_PROP_RENDERER_TEXT_ENGINE_ATLAS_TEXTURE_SIZE       SDL_ttf.renderer_text_engine.create.atlas_texture_size"</code></pre><h2>DESCRIPTION</h2>
<p>These are the supported properties:</p>

<p>• <b>TTF_PROP_RENDERER_TEXT_ENGINE_RENDERER</b> : <br/> the renderer to use for creating textures and drawing text</p>
<p>• <b>TTF_PROP_RENDERER_TEXT_ENGINE_ATLAS_TEXTURE_SIZE</b> : <br/> the size of the texture atlas</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_TextEngine</b> <br/> *) Returns a</p>
<p><b>TTF_TextEngine</b> <br/> object or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_CreateRendererTextEngine</b>(3), <b>•</b>(3), <b>TTF_DestroyRendererTextEngine</b>(3), <b>•</b>(3), <b>TTF_DrawRendererText</b>(3)</p>
