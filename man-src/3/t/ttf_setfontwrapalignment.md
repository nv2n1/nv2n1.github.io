---
title: "TTF_SetFontWrapAlignment(3)"
name: "ttf_setfontwrapalignment"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_setfontwrapalignment/"
description: "TTF_SetFontWrapAlignment – Set a font's current wrap alignment option."
---

<p>TTF_SetFontWrapAlignment – Set a font's current wrap alignment option.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_SetFontWrapAlignment(TTF_Font *font, TTF_HorizontalAlignment align);</code></pre><h2>DESCRIPTION</h2>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to set a new wrap alignment option on.</dd> 
<dt><i>align</i></dt> 
<dd>the new wrap alignment option.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetFontWrapAlignment</b>(3)</p>
