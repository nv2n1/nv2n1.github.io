---
title: "TTF_SetFontScript(3)"
name: "ttf_setfontscript"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_setfontscript/"
description: "TTF_SetFontScript – Set the script to be used for text shaping by a font."
---

<p>TTF_SetFontScript – Set the script to be used for text shaping by a font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetFontScript(TTF_Font *font, Uint32 script);</code></pre><h2>DESCRIPTION</h2>
<p>This returns false if SDL_ttf isn't built with HarfBuzz support.</p>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to modify.</dd> 
<dt><i>script</i></dt> 
<dd>an <br/> ⟨URL: ⟩ <br/> .</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_StringToTag</b>(3)</p>
