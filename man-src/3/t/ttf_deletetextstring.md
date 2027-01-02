---
title: "TTF_DeleteTextString(3)"
name: "ttf_deletetextstring"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_deletetextstring/"
description: "TTF_DeleteTextString – Delete UTF-8 text from a text object."
---

<p>TTF_DeleteTextString – Delete UTF-8 text from a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_DeleteTextString(TTF_Text *text, int offset, int length);</code></pre><h2>DESCRIPTION</h2>
<p>This function may cause the internal text representation to be rebuilt.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to modify.</dd> 
<dt><i>offset</i></dt> 
<dd>the offset, in bytes, from the beginning of the string if &gt;= 0, the offset from the end of the string if &lt; 0. Note that this does not do UTF-8 validation, so you should only delete at UTF-8 sequence boundaries.</dd> 
<dt><i>length</i></dt> 
<dd>the length of text to delete, in bytes, or -1 for the remainder of the string.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_AppendTextString</b>(3), <b>•</b>(3), <b>TTF_InsertTextString</b>(3), <b>•</b>(3), <b>TTF_SetTextString</b>(3)</p>
