---
title: "TTF_GetFontLineSkip(3)"
name: "ttf_getfontlineskip"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfontlineskip/"
description: "TTF_GetFontLineSkip – Query the spacing between lines of text for a font."
---

<p>TTF_GetFontLineSkip – Query the spacing between lines of text for a font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
int TTF_GetFontLineSkip(const TTF_Font *font);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the font's recommended spacing.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetFontLineSkip</b>(3)</p>
