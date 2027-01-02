---
title: "TTF_GetFontFamilyName(3)"
name: "ttf_getfontfamilyname"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfontfamilyname/"
description: "TTF_GetFontFamilyName – Query a font's family name."
---

<p>TTF_GetFontFamilyName – Query a font's family name.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
const char * TTF_GetFontFamilyName(const TTF_Font *font);</code></pre><h2>DESCRIPTION</h2>
<p>This string is dictated by the contents of the font file.</p>
<p>Note that the returned string is to internal storage, and should not be modified or free'd by the caller. The string becomes invalid, with the rest of the font, when <b>font</b> is handed to <b>TTF_CloseFont</b> ().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the font's family name.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
