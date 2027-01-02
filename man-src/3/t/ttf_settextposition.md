---
title: "TTF_SetTextPosition(3)"
name: "ttf_settextposition"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_settextposition/"
description: "TTF_SetTextPosition – Set the position of a text object."
---

<p>TTF_SetTextPosition – Set the position of a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetTextPosition(TTF_Text *text, int x, int y);</code></pre><h2>DESCRIPTION</h2>
<p>This can be used to position multiple text objects within a single wrapping text area.</p>
<p>This function may cause the internal text representation to be rebuilt.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to modify.</dd> 
<dt><i>x</i></dt> 
<dd>the x offset of the upper left corner of this text in pixels.</dd> 
<dt><i>y</i></dt> 
<dd>the y offset of the upper left corner of this text in pixels.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetTextPosition</b>(3)</p>
