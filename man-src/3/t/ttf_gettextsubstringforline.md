---
title: "TTF_GetTextSubStringForLine(3)"
name: "ttf_gettextsubstringforline"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_gettextsubstringforline/"
description: "TTF_GetTextSubStringForLine – Get the substring of a text object that contains the given line."
---

<p>TTF_GetTextSubStringForLine – Get the substring of a text object that contains the given line.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_GetTextSubStringForLine(TTF_Text *text, int line, TTF_SubString *substring);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>line</b> is less than 0, this will return a zero length substring at the beginning of the text with the</p>
<p><b>TTF_SUBSTRING_TEXT_START</b> <br/> flag set. If <b>line</b> is greater than or equal to <b>text-&gt;num_lines</b> this will return a zero length substring at the end of the text with the</p>
<p><b>TTF_SUBSTRING_TEXT_END</b> <br/> flag set.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to query.</dd> 
<dt><i>line</i></dt> 
<dd>a zero-based line index, in the range [0 .. text-&gt;num_lines-1].</dd> 
<dt><i>substring</i></dt> 
<dd>a pointer filled in with the substring containing the offset.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
