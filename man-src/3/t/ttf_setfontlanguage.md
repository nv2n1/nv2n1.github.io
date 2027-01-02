---
title: "TTF_SetFontLanguage(3)"
name: "ttf_setfontlanguage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_setfontlanguage/"
description: "TTF_SetFontLanguage – Set language to be used for text shaping by a font."
---

<p>TTF_SetFontLanguage – Set language to be used for text shaping by a font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetFontLanguage(TTF_Font *font, const char *language_bcp47);</code></pre><h2>DESCRIPTION</h2>
<p>If SDL_ttf was not built with HarfBuzz support, this function returns false.</p>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to specify a language for.</dd> 
<dt><i>language_bcp47</i></dt> 
<dd>a null-terminated string containing the desired language's BCP47 code. Or null to reset the value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
