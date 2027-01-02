---
title: "TTF_ClearFallbackFonts(3)"
name: "ttf_clearfallbackfonts"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_clearfallbackfonts/"
description: "TTF_ClearFallbackFonts – Remove all fallback fonts."
---

<p>TTF_ClearFallbackFonts – Remove all fallback fonts.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_ClearFallbackFonts(TTF_Font *font);</code></pre><h2>DESCRIPTION</h2>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to modify.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_AddFallbackFont</b>(3), <b>•</b>(3), <b>TTF_RemoveFallbackFont</b>(3)</p>
