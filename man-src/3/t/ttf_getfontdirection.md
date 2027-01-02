---
title: "TTF_GetFontDirection(3)"
name: "ttf_getfontdirection"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfontdirection/"
description: "TTF_GetFontDirection – Get the direction to be used for text shaping by a font."
---

<p>TTF_GetFontDirection – Get the direction to be used for text shaping by a font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_Direction TTF_GetFontDirection(TTF_Font *font);</code></pre><h2>DESCRIPTION</h2>
<p>This defaults to <b>TTF_DIRECTION_INVALID</b> <br/> if it hasn't been set.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_Direction</b> ) Returns the direction to be used for text shaping.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
