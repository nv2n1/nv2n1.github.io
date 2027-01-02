---
title: "TTF_DestroyRendererTextEngine(3)"
name: "ttf_destroyrenderertextengine"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_destroyrenderertextengine/"
description: "TTF_DestroyRendererTextEngine – Destroy a text engine created for drawing text on an SDL renderer."
---

<p>TTF_DestroyRendererTextEngine – Destroy a text engine created for drawing text on an SDL renderer.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_DestroyRendererTextEngine(TTF_TextEngine *engine);</code></pre><h2>DESCRIPTION</h2>
<p>All text created by this engine should be destroyed before calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>engine</i></dt> 
<dd>a <b>TTF_TextEngine</b> <br/> object created with <b>TTF_CreateRendererTextEngine</b> ().</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the engine.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_CreateRendererTextEngine</b>(3)</p>
