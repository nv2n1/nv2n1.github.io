---
title: "TTF_GetGlyphImage(3)"
name: "ttf_getglyphimage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getglyphimage/"
description: "TTF_GetGlyphImage – Get the pixel image for a UNICODE codepoint."
---

<p>TTF_GetGlyphImage – Get the pixel image for a UNICODE codepoint.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
SDL_Surface * TTF_GetGlyphImage(TTF_Font *font, Uint32 ch, TTF_ImageType *image_type);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd> 
<dt><i>ch</i></dt> 
<dd>the codepoint to check.</dd> 
<dt><i>image_type</i></dt> 
<dd>a pointer filled in with the glyph image type, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an SDL_Surface containing the glyph, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
