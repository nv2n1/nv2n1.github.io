---
title: "TTF_GetStringSizeWrapped(3)"
name: "ttf_getstringsizewrapped"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getstringsizewrapped/"
description: "TTF_GetStringSizeWrapped – Calculate the dimensions of a rendered string of UTF-8 text."
---

<p>TTF_GetStringSizeWrapped – Calculate the dimensions of a rendered string of UTF-8 text.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_GetStringSizeWrapped(TTF_Font *font, const char *text, size_t length, int wrap_width, int *w, int *h);</code></pre><h2>DESCRIPTION</h2>
<p>This will report the width and height, in pixels, of the space that the specified string will take to fully render.</p>
<p>Text is wrapped to multiple lines on line endings and on word boundaries if it extends beyond <b>wrap_width</b> in pixels.</p>
<p>If wrap_width is 0, this function will only wrap on newline characters.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd> 
<dt><i>text</i></dt> 
<dd>text to calculate, in UTF-8 encoding.</dd> 
<dt><i>length</i></dt> 
<dd>the length of the text, in bytes, or 0 for null terminated text.</dd> 
<dt><i>wrap_width</i></dt> 
<dd>the maximum width or 0 to wrap on newline characters.</dd> 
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
