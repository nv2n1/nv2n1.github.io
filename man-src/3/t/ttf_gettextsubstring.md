---
title: "TTF_GetTextSubString(3)"
name: "ttf_gettextsubstring"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_gettextsubstring/"
description: "TTF_GetTextSubString – Get the substring of a text object that surrounds a text offset."
---

<p>TTF_GetTextSubString – Get the substring of a text object that surrounds a text offset.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_GetTextSubString(TTF_Text *text, int offset, TTF_SubString *substring);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>offset</b> is less than 0, this will return a zero length substring at the beginning of the text with the</p>
<p><b>TTF_SUBSTRING_TEXT_START</b> <br/> flag set. If <b>offset</b> is greater than or equal to the length of the text string, this will return a zero length substring at the end of the text with the</p>
<p><b>TTF_SUBSTRING_TEXT_END</b> <br/> flag set.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to query.</dd> 
<dt><i>offset</i></dt> 
<dd>a byte offset into the text string.</dd> 
<dt><i>substring</i></dt> 
<dd>a pointer filled in with the substring containing the offset.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
