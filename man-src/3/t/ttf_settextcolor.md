---
title: "TTF_SetTextColor(3)"
name: "ttf_settextcolor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_settextcolor/"
description: "TTF_SetTextColor – Set the color of a text object."
---

<p>TTF_SetTextColor – Set the color of a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetTextColor(TTF_Text *text, Uint8 r, Uint8 g, Uint8 b, Uint8 a);</code></pre><h2>DESCRIPTION</h2>
<p>The default text color is white (255, 255, 255, 255).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to modify.</dd> 
<dt><i>r</i></dt> 
<dd>the red color value in the range of 0-255.</dd> 
<dt><i>g</i></dt> 
<dd>the green color value in the range of 0-255.</dd> 
<dt><i>b</i></dt> 
<dd>the blue color value in the range of 0-255.</dd> 
<dt><i>a</i></dt> 
<dd>the alpha value in the range of 0-255.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetTextColor</b>(3), <b>•</b>(3), <b>TTF_SetTextColorFloat</b>(3)</p>
