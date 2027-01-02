---
title: "TTF_SetTextWrapWidth(3)"
name: "ttf_settextwrapwidth"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_settextwrapwidth/"
description: "TTF_SetTextWrapWidth – Set whether wrapping is enabled on a text object."
---

<p>TTF_SetTextWrapWidth – Set whether wrapping is enabled on a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetTextWrapWidth(TTF_Text *text, int wrap_width);</code></pre><h2>DESCRIPTION</h2>
<p>This function may cause the internal text representation to be rebuilt.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to modify.</dd> 
<dt><i>wrap_width</i></dt> 
<dd>the maximum width in pixels, 0 to wrap on newline characters.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetTextWrapWidth</b>(3)</p>
