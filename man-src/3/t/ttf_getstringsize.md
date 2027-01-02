---
title: "TTF_GetStringSize(3)"
name: "ttf_getstringsize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getstringsize/"
description: "TTF_GetStringSize – Calculate the dimensions of a rendered string of UTF-8 text."
---

<p>TTF_GetStringSize – Calculate the dimensions of a rendered string of UTF-8 text.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_GetStringSize(TTF_Font *font, const char *text, size_t length, int *w, int *h);</code></pre><h2>DESCRIPTION</h2>
<p>This will report the width and height, in pixels, of the space that the specified string will take to fully render.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd> 
<dt><i>text</i></dt> 
<dd>text to calculate, in UTF-8 encoding.</dd> 
<dt><i>length</i></dt> 
<dd>the length of the text, in bytes, or 0 for null terminated text.</dd> 
<dt><i>w</i></dt> 
<dd>will be filled with width, in pixels, on return.</dd> 
<dt><i>h</i></dt> 
<dd>will be filled with height, in pixels, on return.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
