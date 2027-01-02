---
title: "TTF_CreateText(3)"
name: "ttf_createtext"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_createtext/"
description: "TTF_CreateText – Create a text object from UTF-8 text and a text engine."
---

<p>TTF_CreateText – Create a text object from UTF-8 text and a text engine.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_Text * TTF_CreateText(TTF_TextEngine *engine, TTF_Font *font, const char *text, size_t length);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>engine</i></dt> 
<dd>the text engine to use when creating the text object, may be NULL.</dd> 
<dt><i>font</i></dt> 
<dd>the font to render with.</dd> 
<dt><i>text</i></dt> 
<dd>the text to use, in UTF-8 encoding.</dd> 
<dt><i>length</i></dt> 
<dd>the length of the text, in bytes, or 0 for null terminated text.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_Text</b> <br/> *) Returns a <b>TTF_Text</b> <br/> object or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font and text engine.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_DestroyText</b>(3)</p>
