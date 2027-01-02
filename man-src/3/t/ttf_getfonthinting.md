---
title: "TTF_GetFontHinting(3)"
name: "ttf_getfonthinting"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfonthinting/"
description: "TTF_GetFontHinting – Query a font's current FreeType hinter setting."
---

<p>TTF_GetFontHinting – Query a font's current FreeType hinter setting.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_HintingFlags TTF_GetFontHinting(const TTF_Font *font);</code></pre><h2>DESCRIPTION</h2>
<p>The hinter setting is a single value:</p>

<p>• <b>TTF_HINTING_NORMAL</b></p>
<p>• <b>TTF_HINTING_LIGHT</b></p>
<p>• <b>TTF_HINTING_MONO</b></p>
<p>• <b>TTF_HINTING_NONE</b></p>
<p>• <b>TTF_HINTING_LIGHT_SUBPIXEL</b> (available in <br/> SDL_ttf 3.0.0 and later)</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_HintingFlags</b> ) Returns the font's current hinter value, or <b>TTF_HINTING_INVALID</b> <br/> if the font is invalid.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetFontHinting</b>(3)</p>
