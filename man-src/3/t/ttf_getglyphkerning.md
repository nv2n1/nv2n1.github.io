---
title: "TTF_GetGlyphKerning(3)"
name: "ttf_getglyphkerning"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getglyphkerning/"
description: "TTF_GetGlyphKerning – Query the kerning size between the glyphs of two UNICODE codepoints."
---

<p>TTF_GetGlyphKerning – Query the kerning size between the glyphs of two UNICODE codepoints.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_GetGlyphKerning(TTF_Font *font, Uint32 previous_ch, Uint32 ch, int *kerning);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd> 
<dt><i>previous_ch</i></dt> 
<dd>the previous codepoint.</dd> 
<dt><i>ch</i></dt> 
<dd>the current codepoint.</dd> 
<dt><i>kerning</i></dt> 
<dd>a pointer filled in with the kerning size between the two glyphs, in pixels, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
