---
title: "TTF_CreateSurfaceTextEngine(3)"
name: "ttf_createsurfacetextengine"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_createsurfacetextengine/"
description: "TTF_CreateSurfaceTextEngine – Create a text engine for drawing text on SDL surfaces."
---

<p>TTF_CreateSurfaceTextEngine – Create a text engine for drawing text on SDL surfaces.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_TextEngine * TTF_CreateSurfaceTextEngine(void);</code></pre><h2>RETURN VALUE</h2>
<p>( <b>TTF_TextEngine</b> <br/> *) Returns a</p>
<p><b>TTF_TextEngine</b> <br/> object or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_DestroySurfaceTextEngine</b>(3), <b>•</b>(3), <b>TTF_DrawSurfaceText</b>(3)</p>
