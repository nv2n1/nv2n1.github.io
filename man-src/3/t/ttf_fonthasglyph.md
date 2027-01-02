---
title: "TTF_FontHasGlyph(3)"
name: "ttf_fonthasglyph"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_fonthasglyph/"
description: "TTF_FontHasGlyph – Check whether a glyph is provided by the font for a UNICODE codepoint."
---

<p>TTF_FontHasGlyph – Check whether a glyph is provided by the font for a UNICODE codepoint.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_FontHasGlyph(TTF_Font *font, Uint32 ch);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd> 
<dt><i>ch</i></dt> 
<dd>the codepoint to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if font provides a glyph for this character, false if not.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
