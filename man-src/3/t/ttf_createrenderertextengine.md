---
title: "TTF_CreateRendererTextEngine(3)"
name: "ttf_createrenderertextengine"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_createrenderertextengine/"
description: "TTF_CreateRendererTextEngine – Create a text engine for drawing text on an SDL renderer."
---

<p>TTF_CreateRendererTextEngine – Create a text engine for drawing text on an SDL renderer.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_TextEngine * TTF_CreateRendererTextEngine(SDL_Renderer *renderer);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer to use for creating textures and drawing text.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_TextEngine</b> <br/> *) Returns a</p>
<p><b>TTF_TextEngine</b> <br/> object or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_DestroyRendererTextEngine</b>(3), <b>•</b>(3), <b>TTF_DrawRendererText</b>(3), <b>•</b>(3), <b>TTF_CreateRendererTextEngineWithProperties</b>(3)</p>
