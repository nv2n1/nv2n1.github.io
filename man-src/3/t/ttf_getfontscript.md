---
title: "TTF_GetFontScript(3)"
name: "ttf_getfontscript"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfontscript/"
description: "TTF_GetFontScript – Get the script used for text shaping a font."
---

<p>TTF_GetFontScript – Get the script used for text shaping a font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
Uint32 TTF_GetFontScript(TTF_Font *font);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an</p>
<p> <br/> ⟨URL: ⟩</p>
<p>or 0 if a script hasn't been set.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_TagToString</b>(3)</p>
