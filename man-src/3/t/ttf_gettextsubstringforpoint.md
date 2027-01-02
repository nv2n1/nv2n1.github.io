---
title: "TTF_GetTextSubStringForPoint(3)"
name: "ttf_gettextsubstringforpoint"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_gettextsubstringforpoint/"
description: "TTF_GetTextSubStringForPoint – Get the portion of a text string that is closest to a point."
---

<p>TTF_GetTextSubStringForPoint – Get the portion of a text string that is closest to a point.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_GetTextSubStringForPoint(TTF_Text *text, int x, int y, TTF_SubString *substring);</code></pre><h2>DESCRIPTION</h2>
<p>This will return the closest substring of text to the given point.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to query.</dd> 
<dt><i>x</i></dt> 
<dd>the x coordinate relative to the left side of the text, may be outside the bounds of the text area.</dd> 
<dt><i>y</i></dt> 
<dd>the y coordinate relative to the top side of the text, may be outside the bounds of the text area.</dd> 
<dt><i>substring</i></dt> 
<dd>a pointer filled in with the closest substring of text to the given point.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
