---
title: "TTF_GetFontDPI(3)"
name: "ttf_getfontdpi"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfontdpi/"
description: "TTF_GetFontDPI – Get font target resolutions, in dots per inch."
---

<p>TTF_GetFontDPI – Get font target resolutions, in dots per inch.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
bool TTF_GetFontDPI(TTF_Font *font, int *hdpi, int *vdpi);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd> 
<dt><i>hdpi</i></dt> 
<dd>a pointer filled in with the target horizontal DPI.</dd> 
<dt><i>vdpi</i></dt> 
<dd>a pointer filled in with the target vertical DPI.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the font.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetFontSizeDPI</b>(3)</p>
