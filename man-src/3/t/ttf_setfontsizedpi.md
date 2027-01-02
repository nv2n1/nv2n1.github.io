---
title: "TTF_SetFontSizeDPI(3)"
name: "ttf_setfontsizedpi"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_setfontsizedpi/"
description: "TTF_SetFontSizeDPI – Set font size dynamically with target resolutions, in dots per inch."
---

<p>TTF_SetFontSizeDPI – Set font size dynamically with target resolutions, in dots per inch.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_SetFontSizeDPI(TTF_Font *font, float ptsize, int hdpi, int vdpi);</code></pre><h2>DESCRIPTION</h2>
<p>This updates any <b>TTF_Text</b> <br/> objects using this font, and clears already-generated glyphs, if any, from the cache.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to resize.</dd> 
<dt><i>ptsize</i></dt> 
<dd>the new point size.</dd> 
<dt><i>hdpi</i></dt> 
<dd>the target horizontal DPI.</dd> 
<dt><i>vdpi</i></dt> 
<dd>the target vertical DPI.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetFontSize</b>(3), <b>•</b>(3), <b>TTF_GetFontSizeDPI</b>(3)</p>
