---
title: "TTF_GetGlyphImageForIndex(3)"
name: "ttf_getglyphimageforindex"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getglyphimageforindex/"
description: "TTF_GetGlyphImageForIndex – Get the pixel image for a character index."
---

<p>TTF_GetGlyphImageForIndex – Get the pixel image for a character index.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
SDL_Surface * TTF_GetGlyphImageForIndex(TTF_Font *font, Uint32 glyph_index, TTF_ImageType *image_type);</code></pre><h2>DESCRIPTION</h2>
<p>This is useful for text engine implementations, which can call this with the <b>glyph_index</b> in a <b>TTF_CopyOperation</b></p>

 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd> 
<dt><i>glyph_index</i></dt> 
<dd>the index of the glyph to return.</dd> 
<dt><i>image_type</i></dt> 
<dd>a pointer filled in with the glyph image type, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an SDL_Surface containing the glyph, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
