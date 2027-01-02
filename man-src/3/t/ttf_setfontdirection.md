---
title: "TTF_SetFontDirection(3)"
name: "ttf_setfontdirection"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_setfontdirection/"
description: "TTF_SetFontDirection – Set the direction to be used for text shaping by a font."
---

<p>TTF_SetFontDirection – Set the direction to be used for text shaping by a font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetFontDirection(TTF_Font *font, TTF_Direction direction);</code></pre><h2>DESCRIPTION</h2>
<p>This function only supports left-to-right text shaping if SDL_ttf was not built with HarfBuzz support.</p>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to modify.</dd> 
<dt><i>direction</i></dt> 
<dd>the new direction for text to flow.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
