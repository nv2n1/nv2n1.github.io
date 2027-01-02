---
title: "TTF_TextWrapWhitespaceVisible(3)"
name: "ttf_textwrapwhitespacevisible"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_textwrapwhitespacevisible/"
description: "TTF_TextWrapWhitespaceVisible – Return whether whitespace is shown when wrapping a text object."
---

<p>TTF_TextWrapWhitespaceVisible – Return whether whitespace is shown when wrapping a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_TextWrapWhitespaceVisible(TTF_Text *text);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the <b>TTF_Text</b> <br/> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if whitespace is shown when wrapping text, or false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetTextWrapWhitespaceVisible</b>(3)</p>
