---
title: "TTF_GetTextSubStringsForRange(3)"
name: "ttf_gettextsubstringsforrange"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_gettextsubstringsforrange/"
description: "TTF_GetTextSubStringsForRange – Get the substrings of a text object that contain a range of text."
---

<p>TTF_GetTextSubStringsForRange – Get the substrings of a text object that contain a range of text.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_SubString ** TTF_GetTextSubStringsForRange(TTF_Text *text, int offset, int length, int *count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to query.</dd> 
<dt><i>offset</i></dt> 
<dd>a byte offset into the text string.</dd> 
<dt><i>length</i></dt> 
<dd>the length of the range being queried, in bytes, or -1 for the remainder of the string.</dd> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of substrings returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_SubString</b> <i>) Returns a NULL terminated array of</i> substring pointers or NULL on failure; call SDL_GetError() for more information. This is a single allocation that should be freed with SDL_free() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
