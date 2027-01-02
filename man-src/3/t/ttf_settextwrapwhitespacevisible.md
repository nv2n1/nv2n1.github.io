---
title: "TTF_SetTextWrapWhitespaceVisible(3)"
name: "ttf_settextwrapwhitespacevisible"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_settextwrapwhitespacevisible/"
description: "TTF_SetTextWrapWhitespaceVisible – Set whether whitespace should be visible when wrapping a text object."
---

<p>TTF_SetTextWrapWhitespaceVisible – Set whether whitespace should be visible when wrapping a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetTextWrapWhitespaceVisible(TTF_Text *text, bool visible);</code></pre><h2>DESCRIPTION</h2>
<p>If the whitespace is visible, it will take up space for purposes of alignment and wrapping. This is good for editing, but looks better when centered or aligned if whitespace around line wrapping is hidden. This defaults false.</p>
<p>This function may cause the internal text representation to be rebuilt.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to modify.</dd> 
<dt><i>visible</i></dt> 
<dd>true to show whitespace when wrapping text, false to hide it.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_TextWrapWhitespaceVisible</b>(3)</p>
