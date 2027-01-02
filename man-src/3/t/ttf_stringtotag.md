---
title: "TTF_StringToTag(3)"
name: "ttf_stringtotag"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_stringtotag/"
description: "TTF_StringToTag – Convert from a 4 character string to a 32-bit tag."
---

<p>TTF_StringToTag – Convert from a 4 character string to a 32-bit tag.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
Uint32 TTF_StringToTag(const char *string);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>string</i></dt> 
<dd>the 4 character string to convert.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the 32-bit representation of the string.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_TagToString</b>(3)</p>
