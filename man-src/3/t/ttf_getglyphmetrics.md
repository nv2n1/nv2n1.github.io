---
title: "TTF_GetGlyphMetrics(3)"
name: "ttf_getglyphmetrics"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getglyphmetrics/"
description: "TTF_GetGlyphMetrics – Query the metrics (dimensions) of a font's glyph for a UNICODE codepoint."
---

<p>TTF_GetGlyphMetrics – Query the metrics (dimensions) of a font's glyph for a UNICODE codepoint.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_GetGlyphMetrics(TTF_Font *font, Uint32 ch, int *minx, int *maxx, int *miny, int *maxy, int *advance);</code></pre><h2>DESCRIPTION</h2>
<p>To understand what these metrics mean, here is a useful link:</p>
<p>https://freetype.sourceforge.net/freetype2/docs/tutorial/step2.html</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd> 
<dt><i>ch</i></dt> 
<dd>the codepoint to check.</dd> 
<dt><i>minx</i></dt> 
<dd>a pointer filled in with the minimum x coordinate of the glyph from the left edge of its bounding box. This value may be negative.</dd> 
<dt><i>maxx</i></dt> 
<dd>a pointer filled in with the maximum x coordinate of the glyph from the left edge of its bounding box.</dd> 
<dt><i>miny</i></dt> 
<dd>a pointer filled in with the minimum y coordinate of the glyph from the bottom edge of its bounding box. This value may be negative.</dd> 
<dt><i>maxy</i></dt> 
<dd>a pointer filled in with the maximum y coordinate of the glyph from the bottom edge of its bounding box.</dd> 
<dt><i>advance</i></dt> 
<dd>a pointer filled in with the distance to the next glyph from the left edge of this glyph's bounding box.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
