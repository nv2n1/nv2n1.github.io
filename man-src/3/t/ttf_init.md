---
title: "TTF_Init(3)"
name: "ttf_init"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_init/"
description: "TTF_Init – Initialize SDL_ttf."
---

<p>TTF_Init – Initialize SDL_ttf.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_Init(void);</code></pre><h2>DESCRIPTION</h2>
<p>You must successfully call this function before it is safe to call any other function in this library.</p>
<p>It is safe to call this more than once, and each successful</p>
<p><b>TTF_Init</b> () call should be paired with a matching</p>
<p><b>TTF_Quit</b> () call.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_Quit</b>(3)</p>
