---
title: "TTF_GetGPUTextDrawData(3)"
name: "ttf_getgputextdrawdata"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getgputextdrawdata/"
description: "TTF_GetGPUTextDrawData – Get the geometry data needed for drawing the text."
---

<p>TTF_GetGPUTextDrawData – Get the geometry data needed for drawing the text.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_GPUAtlasDrawSequence * TTF_GetGPUTextDrawData(TTF_Text *text);</code></pre><h2>DESCRIPTION</h2>
<p><b>text</b> must have been created using a <b>TTF_TextEngine</b> <br/> from</p>
<p><b>TTF_CreateGPUTextEngine</b> ().</p>
<p>The positive X-axis is taken towards the right and the positive Y-axis is taken upwards for both the vertex and the texture coordinates, i.e, it follows the same convention used by the SDL_GPU API. If you want to use a different coordinate system you will need to transform the vertices yourself.</p>
<p>If the text looks blocky use linear filtering.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the text to draw.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_GPUAtlasDrawSequence</b> <br/> *) Returns a NULL terminated linked list of</p>
<p><b>TTF_GPUAtlasDrawSequence</b> <br/> objects or NULL if the passed text is empty or in case of failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_CreateGPUTextEngine</b>(3), <b>•</b>(3), <b>TTF_CreateText</b>(3)</p>
