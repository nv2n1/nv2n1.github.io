---
title: "TTF_GetFontWrapAlignment(3)"
name: "ttf_getfontwrapalignment"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfontwrapalignment/"
description: "TTF_GetFontWrapAlignment – Query a font's current wrap alignment option."
---

<p>TTF_GetFontWrapAlignment – Query a font's current wrap alignment option.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_HorizontalAlignment TTF_GetFontWrapAlignment(const TTF_Font *font);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_HorizontalAlignment</b> ) Returns the font's current wrap alignment option.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetFontWrapAlignment</b>(3)</p>
