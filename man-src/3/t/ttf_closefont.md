---
title: "TTF_CloseFont(3)"
name: "ttf_closefont"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_closefont/"
description: "TTF_CloseFont – Dispose of a previously-created font."
---

<p>TTF_CloseFont – Dispose of a previously-created font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_CloseFont(TTF_Font *font);</code></pre><h2>DESCRIPTION</h2>
<p>Call this when done with a font. This function will free any resources associated with it. It is safe to call this function on NULL, for example on the result of a failed call to <b>TTF_OpenFont</b> ().</p>
<p>The font is not valid after being passed to this function. String pointers from functions that return information on this font, such as</p>
<p><b>TTF_GetFontFamilyName</b> () and</p>
<p><b>TTF_GetFontStyleName</b> (), are no longer valid after this call, as well.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to dispose of.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should not be called while any other thread is using the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_OpenFont</b>(3), <b>•</b>(3), <b>TTF_OpenFontIO</b>(3)</p>
