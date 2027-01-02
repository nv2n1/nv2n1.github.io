---
title: "TTF_DestroyText(3)"
name: "ttf_destroytext"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_destroytext/"
description: "TTF_DestroyText – Destroy a text object created by a text engine."
---

<p>TTF_DestroyText – Destroy a text object created by a text engine.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_DestroyText(TTF_Text *text);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the text to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the text.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_CreateText</b>(3)</p>
