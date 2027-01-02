---
title: "TTF_GetTextPosition(3)"
name: "ttf_gettextposition"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_gettextposition/"
description: "TTF_GetTextPosition – Get the position of a text object."
---

<p>TTF_GetTextPosition – Get the position of a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_GetTextPosition(TTF_Text *text, int *x, int *y);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to query.</dd> 
<dt><i>x</i></dt> 
<dd>a pointer filled in with the x offset of the upper left corner of this text in pixels, may be NULL.</dd> 
<dt><i>y</i></dt> 
<dd>a pointer filled in with the y offset of the upper left corner of this text in pixels, may be NULL.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetTextPosition</b>(3)</p>
