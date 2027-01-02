---
title: "TTF_GetFontStyle(3)"
name: "ttf_getfontstyle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfontstyle/"
description: "TTF_GetFontStyle – Query a font's current style."
---

<p>TTF_GetFontStyle – Query a font's current style.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_FontStyleFlags TTF_GetFontStyle(const TTF_Font *font);</code></pre><h2>DESCRIPTION</h2>
<p>The font styles are a set of bit flags, OR'd together:</p>

<p>• <b>TTF_STYLE_NORMAL</b> (is zero)</p>
<p>• <b>TTF_STYLE_BOLD</b></p>
<p>• <b>TTF_STYLE_ITALIC</b></p>
<p>• <b>TTF_STYLE_UNDERLINE</b></p>
<p>• <b>TTF_STYLE_STRIKETHROUGH</b></p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_FontStyleFlags</b> ) Returns the current font style, as a set of bit flags.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetFontStyle</b>(3)</p>
