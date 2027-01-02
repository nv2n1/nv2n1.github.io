---
title: "TTF_GetFontGeneration(3)"
name: "ttf_getfontgeneration"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfontgeneration/"
description: "TTF_GetFontGeneration – Get the font generation."
---

<p>TTF_GetFontGeneration – Get the font generation.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
Uint32 TTF_GetFontGeneration(TTF_Font *font);</code></pre><h2>DESCRIPTION</h2>
<p>The generation is incremented each time font properties change that require rebuilding glyphs, such as style, size, etc.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the font generation or 0 on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
