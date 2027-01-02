---
title: "TTF_GetFontWeight(3)"
name: "ttf_getfontweight"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfontweight/"
description: "TTF_GetFontWeight – Query a font's weight, in terms of the lightness/heaviness of the strokes."
---

<p>TTF_GetFontWeight – Query a font's weight, in terms of the lightness/heaviness of the strokes.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
int TTF_GetFontWeight(const TTF_Font *font);
#define TTF_FONT_WEIGHT_THIN        100 /**&lt; Thin (100) named font weight value */
#define TTF_FONT_WEIGHT_EXTRA_LIGHT 200 /**&lt; ExtraLight (200) named font weight value */
#define TTF_FONT_WEIGHT_LIGHT       300 /**&lt; Light (300) named font weight value */
#define TTF_FONT_WEIGHT_NORMAL      400 /**&lt; Normal (400) named font weight value */
#define TTF_FONT_WEIGHT_MEDIUM      500 /**&lt; Medium (500) named font weight value */
#define TTF_FONT_WEIGHT_SEMI_BOLD   600 /**&lt; SemiBold (600) named font weight value */
#define TTF_FONT_WEIGHT_BOLD        700 /**&lt; Bold (700) named font weight value */
#define TTF_FONT_WEIGHT_EXTRA_BOLD  800 /**&lt; ExtraBold (800) named font weight value */
#define TTF_FONT_WEIGHT_BLACK       900 /**&lt; Black (900) named font weight value */
#define TTF_FONT_WEIGHT_EXTRA_BLACK 950 /**&lt; ExtraBlack (950) named font weight value */</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the font's current weight.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.2.2.</p>
