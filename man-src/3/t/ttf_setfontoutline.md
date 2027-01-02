---
title: "TTF_SetFontOutline(3)"
name: "ttf_setfontoutline"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_setfontoutline/"
description: "TTF_SetFontOutline – Set a font's current outline."
---

<p>TTF_SetFontOutline – Set a font's current outline.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetFontOutline(TTF_Font *font, int outline);</code></pre><h2>DESCRIPTION</h2>
<p>This uses the font properties</p>
<p><b>TTF_PROP_FONT_OUTLINE_LINE_CAP_NUMBER</b> ,</p>
<p><b>TTF_PROP_FONT_OUTLINE_LINE_JOIN_NUMBER</b> , and</p>
<p><b>TTF_PROP_FONT_OUTLINE_MITER_LIMIT_NUMBER</b> when setting the font outline.</p>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font, and clears already-generated glyphs, if any, from the cache.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to set a new outline on.</dd> 
<dt><i>outline</i></dt> 
<dd>positive outline value, 0 to default.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetFontOutline</b>(3)</p>
