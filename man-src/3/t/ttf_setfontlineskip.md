---
title: "TTF_SetFontLineSkip(3)"
name: "ttf_setfontlineskip"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_setfontlineskip/"
description: "TTF_SetFontLineSkip – Set the spacing between lines of text for a font."
---

<p>TTF_SetFontLineSkip – Set the spacing between lines of text for a font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_SetFontLineSkip(TTF_Font *font, int lineskip);</code></pre><h2>DESCRIPTION</h2>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to modify.</dd> 
<dt><i>lineskip</i></dt> 
<dd>the new line spacing for the font.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetFontLineSkip</b>(3)</p>
