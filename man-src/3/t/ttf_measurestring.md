---
title: "TTF_MeasureString(3)"
name: "ttf_measurestring"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_measurestring/"
description: "TTF_MeasureString – Calculate how much of a UTF-8 string will fit in a given width."
---

<p>TTF_MeasureString – Calculate how much of a UTF-8 string will fit in a given width.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_MeasureString(TTF_Font *font, const char *text, size_t length, int max_width, int *measured_width, size_t *measured_length);</code></pre><h2>DESCRIPTION</h2>
<p>This reports the number of characters that can be rendered before reaching <b>max_width</b> .</p>
<p>This does not need to render the string to do this calculation.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd> 
<dt><i>text</i></dt> 
<dd>text to calculate, in UTF-8 encoding.</dd> 
<dt><i>length</i></dt> 
<dd>the length of the text, in bytes, or 0 for null terminated text.</dd> 
<dt><i>max_width</i></dt> 
<dd>maximum width, in pixels, available for the string, or 0 for unbounded width.</dd> 
<dt><i>measured_width</i></dt> 
<dd>a pointer filled in with the width, in pixels, of the string that will fit, may be NULL.</dd> 
<dt><i>measured_length</i></dt> 
<dd>a pointer filled in with the length, in bytes, of the string that will fit, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
