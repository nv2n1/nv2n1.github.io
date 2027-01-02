---
title: "TTF_SetTextFont(3)"
name: "ttf_settextfont"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_settextfont/"
description: "TTF_SetTextFont – Set the font used by a text object."
---

<p>TTF_SetTextFont – Set the font used by a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetTextFont(TTF_Text *text, TTF_Font *font);</code></pre><h2>DESCRIPTION</h2>
<p>When a text object has a font, any changes to the font will automatically regenerate the text. If you set the font to NULL, the text will continue to render but changes to the font will no longer affect the text.</p>
<p>This function may cause the internal text representation to be rebuilt.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to modify.</dd> 
<dt><i>font</i></dt> 
<dd>the font to use, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns false if the text pointer is null; otherwise, true. call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetTextFont</b>(3)</p>
