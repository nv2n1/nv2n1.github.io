---
title: "TTF_TagToString(3)"
name: "ttf_tagtostring"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_tagtostring/"
description: "TTF_TagToString – Convert from a 32-bit tag to a 4 character string."
---

<p>TTF_TagToString – Convert from a 32-bit tag to a 4 character string.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_TagToString(Uint32 tag, char *string, size_t size);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>tag</i></dt> 
<dd>the 32-bit tag to convert.</dd> 
<dt><i>string</i></dt> 
<dd>a pointer filled in with the 4 character representation of the tag.</dd> 
<dt><i>size</i></dt> 
<dd>the size of the buffer pointed at by string, should be at least 4.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_TagToString</b>(3)</p>
