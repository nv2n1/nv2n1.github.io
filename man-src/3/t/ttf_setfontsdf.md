---
title: "TTF_SetFontSDF(3)"
name: "ttf_setfontsdf"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_setfontsdf/"
description: "TTF_SetFontSDF – Enable Signed Distance Field rendering for a font."
---

<p>TTF_SetFontSDF – Enable Signed Distance Field rendering for a font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetFontSDF(TTF_Font *font, bool enabled);</code></pre><h2>DESCRIPTION</h2>
<p>SDF is a technique that helps fonts look sharp even when scaling and rotating, and requires special shader support for display.</p>
<p>This works with Blended APIs, and generates the raw signed distance values in the alpha channel of the resulting texture.</p>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font, and clears already-generated glyphs, if any, from the cache.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to set SDF support on.</dd> 
<dt><i>enabled</i></dt> 
<dd>true to enable SDF, false to disable.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetFontSDF</b>(3)</p>
