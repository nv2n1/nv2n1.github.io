---
title: "TTF_GetPreviousTextSubString(3)"
name: "ttf_getprevioustextsubstring"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getprevioustextsubstring/"
description: "TTF_GetPreviousTextSubString – Get the previous substring in a text object"
---

<p>TTF_GetPreviousTextSubString – Get the previous substring in a text object</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_GetPreviousTextSubString(TTF_Text *text, const TTF_SubString *substring, TTF_SubString *previous);</code></pre><h2>DESCRIPTION</h2>
<p>If called at the start of the text, this will return a zero length substring with the <b>TTF_SUBSTRING_TEXT_START</b></p>
<p>flag set.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to query.</dd> 
<dt><i>substring</i></dt> 
<dd>the <b>TTF_SubString</b> <br/> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
