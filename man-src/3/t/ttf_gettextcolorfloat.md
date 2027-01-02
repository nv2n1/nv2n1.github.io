---
title: "TTF_GetTextColorFloat(3)"
name: "ttf_gettextcolorfloat"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_gettextcolorfloat/"
description: "TTF_GetTextColorFloat – Get the color of a text object."
---

<p>TTF_GetTextColorFloat – Get the color of a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_GetTextColorFloat(TTF_Text *text, float *r, float *g, float *b, float *a);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to query.</dd> 
<dt><i>r</i></dt> 
<dd>a pointer filled in with the red color value, normally in the range of 0-1, may be NULL.</dd> 
<dt><i>g</i></dt> 
<dd>a pointer filled in with the green color value, normally in the range of 0-1, may be NULL.</dd> 
<dt><i>b</i></dt> 
<dd>a pointer filled in with the blue color value, normally in the range of 0-1, may be NULL.</dd> 
<dt><i>a</i></dt> 
<dd>a pointer filled in with the alpha value in the range of 0-1, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetTextColor</b>(3), <b>•</b>(3), <b>TTF_SetTextColorFloat</b>(3)</p>
