---
title: "TTF_GetGlyphScript(3)"
name: "ttf_getglyphscript"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getglyphscript/"
description: "TTF_GetGlyphScript – Get the script used by a 32-bit codepoint."
---

<p>TTF_GetGlyphScript – Get the script used by a 32-bit codepoint.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
Uint32 TTF_GetGlyphScript(Uint32 ch);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>ch</i></dt> 
<dd>the character code to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an</p>
<p> <br/> ⟨URL: ⟩</p>
<p>on success, or 0 on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is thread-safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_TagToString</b>(3)</p>
