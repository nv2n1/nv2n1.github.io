---
title: "TTF_SetFontHinting(3)"
name: "ttf_setfonthinting"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_setfonthinting/"
description: "TTF_SetFontHinting – Set a font's current hinter setting."
---

<p>TTF_SetFontHinting – Set a font's current hinter setting.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_SetFontHinting(TTF_Font *font, TTF_HintingFlags hinting);</code></pre><h2>DESCRIPTION</h2>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font, and clears already-generated glyphs, if any, from the cache.</p>
<p>The hinter setting is a single value:</p>

<p>• <b>TTF_HINTING_NORMAL</b></p>
<p>• <b>TTF_HINTING_LIGHT</b></p>
<p>• <b>TTF_HINTING_MONO</b></p>
<p>• <b>TTF_HINTING_NONE</b></p>
<p>• <b>TTF_HINTING_LIGHT_SUBPIXEL</b> (available in <br/> SDL_ttf 3.0.0 and later)</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to set a new hinter setting on.</dd> 
<dt><i>hinting</i></dt> 
<dd>the new hinter setting.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetFontHinting</b>(3)</p>
