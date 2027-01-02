---
title: "TTF_FontIsScalable(3)"
name: "ttf_fontisscalable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_fontisscalable/"
description: "TTF_FontIsScalable – Query whether a font is scalable or not."
---

<p>TTF_FontIsScalable – Query whether a font is scalable or not.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_FontIsScalable(const TTF_Font *font);</code></pre><h2>DESCRIPTION</h2>
<p>Scalability lets us distinguish between outline and bitmap fonts.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the font is scalable, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetFontSDF</b>(3)</p>
