---
title: "TTF_CopyFont(3)"
name: "ttf_copyfont"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_copyfont/"
description: "TTF_CopyFont – Create a copy of an existing font."
---

<p>TTF_CopyFont – Create a copy of an existing font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_Font * TTF_CopyFont(TTF_Font *existing_font);</code></pre><h2>DESCRIPTION</h2>
<p>The copy will be distinct from the original, but will share the font file and have the same size and style as the original.</p>
<p>When done with the returned <b>TTF_Font</b> , use</p>
<p><b>TTF_CloseFont</b> () to dispose of it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>existing_font</i></dt> 
<dd>the font to copy.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_Font</b> <br/> *) Returns a valid <b>TTF_Font</b> , or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the original font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_CloseFont</b>(3)</p>
