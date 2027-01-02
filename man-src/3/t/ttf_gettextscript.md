---
title: "TTF_GetTextScript(3)"
name: "ttf_gettextscript"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_gettextscript/"
description: "TTF_GetTextScript – Get the script used for text shaping a text object."
---

<p>TTF_GetTextScript – Get the script used for text shaping a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
Uint32 TTF_GetTextScript(TTF_Text *text);</code></pre><h2>DESCRIPTION</h2>
<p>This defaults to the script of the font used by the text object.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the text to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an</p>
<p> <br/> ⟨URL: ⟩</p>
<p>or 0 if a script hasn't been set on either the text object or the font.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_TagToString</b>(3)</p>
