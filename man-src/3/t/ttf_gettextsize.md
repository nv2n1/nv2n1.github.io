---
title: "TTF_GetTextSize(3)"
name: "ttf_gettextsize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_gettextsize/"
description: "TTF_GetTextSize – Get the size of a text object."
---

<p>TTF_GetTextSize – Get the size of a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_GetTextSize(TTF_Text *text, int *w, int *h);</code></pre><h2>DESCRIPTION</h2>
<p>The size of the text may change when the font or font style and size change.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to query.</dd> 
<dt><i>w</i></dt> 
<dd>a pointer filled in with the width of the text, in pixels, may be NULL.</dd> 
<dt><i>h</i></dt> 
<dd>a pointer filled in with the height of the text, in pixels, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
