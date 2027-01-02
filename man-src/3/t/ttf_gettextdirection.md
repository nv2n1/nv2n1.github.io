---
title: "TTF_GetTextDirection(3)"
name: "ttf_gettextdirection"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_gettextdirection/"
description: "TTF_GetTextDirection – Get the direction to be used for text shaping a text object."
---

<p>TTF_GetTextDirection – Get the direction to be used for text shaping a text object.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_Direction TTF_GetTextDirection(TTF_Text *text);</code></pre><h2>DESCRIPTION</h2>
<p>This defaults to the direction of the font used by the text object.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the text to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_Direction</b> ) Returns the direction to be used for text shaping.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
