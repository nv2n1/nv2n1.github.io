---
title: "TTF_AddFallbackFont(3)"
name: "ttf_addfallbackfont"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_addfallbackfont/"
description: "TTF_AddFallbackFont – Add a fallback font."
---

<p>TTF_AddFallbackFont – Add a fallback font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_AddFallbackFont(TTF_Font *font, TTF_Font *fallback);</code></pre><h2>DESCRIPTION</h2>
<p>Add a font that will be used for glyphs that are not in the current font. The fallback font should have the same size and style as the current font.</p>
<p>If there are multiple fallback fonts, they are used in the order added.</p>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to modify.</dd> 
<dt><i>fallback</i></dt> 
<dd>the font to add as a fallback.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created both fonts.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_ClearFallbackFonts</b>(3), <b>•</b>(3), <b>TTF_RemoveFallbackFont</b>(3)</p>
