---
title: "TTF_SetFontKerning(3)"
name: "ttf_setfontkerning"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_setfontkerning/"
description: "TTF_SetFontKerning – Set if kerning is enabled for a font."
---

<p>TTF_SetFontKerning – Set if kerning is enabled for a font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_SetFontKerning(TTF_Font *font, bool enabled);</code></pre><h2>DESCRIPTION</h2>
<p>Newly-opened fonts default to allowing kerning. This is generally a good policy unless you have a strong reason to disable it, as it tends to produce better rendering (with kerning disabled, some fonts might render the word <b>kerning</b> as something that looks like <b>keming</b> for example).</p>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to set kerning on.</dd> 
<dt><i>enabled</i></dt> 
<dd>true to enable kerning, false to disable.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetFontKerning</b>(3)</p>
