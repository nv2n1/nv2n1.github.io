---
title: "TTF_SetTextString(3)"
name: "ttf_settextstring"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_settextstring/"
description: "TTF_SetTextString – Set the UTF-8 text used by a text object."
---

<p>TTF_SetTextString – Set the UTF-8 text used by a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetTextString(TTF_Text *text, const char *string, size_t length);</code></pre><h2>DESCRIPTION</h2>
<p>This function may cause the internal text representation to be rebuilt.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to modify.</dd> 
<dt><i>string</i></dt> 
<dd>the UTF-8 text to use, may be NULL.</dd> 
<dt><i>length</i></dt> 
<dd>the length of the text, in bytes, or 0 for null terminated text.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_AppendTextString</b>(3), <b>•</b>(3), <b>TTF_DeleteTextString</b>(3), <b>•</b>(3), <b>TTF_InsertTextString</b>(3)</p>
