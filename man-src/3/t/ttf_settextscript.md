---
title: "TTF_SetTextScript(3)"
name: "ttf_settextscript"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_settextscript/"
description: "TTF_SetTextScript – Set the script to be used for text shaping a text object."
---

<p>TTF_SetTextScript – Set the script to be used for text shaping a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetTextScript(TTF_Text *text, Uint32 script);</code></pre><h2>DESCRIPTION</h2>
<p>This returns false if SDL_ttf isn't built with HarfBuzz support.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the text to modify.</dd> 
<dt><i>script</i></dt> 
<dd>an <br/> ⟨URL: ⟩ <br/> .</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_StringToTag</b>(3)</p>
