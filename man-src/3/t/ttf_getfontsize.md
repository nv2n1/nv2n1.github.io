---
title: "TTF_GetFontSize(3)"
name: "ttf_getfontsize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfontsize/"
description: "TTF_GetFontSize – Get the size of a font."
---

<p>TTF_GetFontSize – Get the size of a font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
float TTF_GetFontSize(TTF_Font *font);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the size of the font, or 0.0f on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetFontSize</b>(3), <b>•</b>(3), <b>TTF_SetFontSizeDPI</b>(3)</p>
