---
title: "TTF_GetTextEngine(3)"
name: "ttf_gettextengine"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_gettextengine/"
description: "TTF_GetTextEngine – Get the text engine used by a text object."
---

<p>TTF_GetTextEngine – Get the text engine used by a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_TextEngine * TTF_GetTextEngine(TTF_Text *text);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_TextEngine</b> <br/> *) Returns the</p>
<p><b>TTF_TextEngine</b> <br/> used by the text on success or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetTextEngine</b>(3)</p>
