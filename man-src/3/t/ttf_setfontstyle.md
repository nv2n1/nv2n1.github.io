---
title: "TTF_SetFontStyle(3)"
name: "ttf_setfontstyle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_setfontstyle/"
description: "TTF_SetFontStyle – Set a font's current style."
---

<p>TTF_SetFontStyle – Set a font's current style.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
void TTF_SetFontStyle(TTF_Font *font, TTF_FontStyleFlags style);</code></pre><h2>DESCRIPTION</h2>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font, and clears already-generated glyphs, if any, from the cache.</p>
<p>The font styles are a set of bit flags, OR'd together:</p>

<p>• <b>TTF_STYLE_NORMAL</b> (is zero)</p>
<p>• <b>TTF_STYLE_BOLD</b></p>
<p>• <b>TTF_STYLE_ITALIC</b></p>
<p>• <b>TTF_STYLE_UNDERLINE</b></p>
<p>• <b>TTF_STYLE_STRIKETHROUGH</b></p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to set a new style on.</dd> 
<dt><i>style</i></dt> 
<dd>the new style values to set, OR'd together.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetFontStyle</b>(3)</p>
