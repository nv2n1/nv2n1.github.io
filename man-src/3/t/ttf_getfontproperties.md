---
title: "TTF_GetFontProperties(3)"
name: "ttf_getfontproperties"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_getfontproperties/"
description: "TTF_GetFontProperties – Get the properties associated with a font."
---

<p>TTF_GetFontProperties – Get the properties associated with a font.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
SDL_PropertiesID TTF_GetFontProperties(TTF_Font *font);
#define TTF_PROP_FONT_OUTLINE_LINE_CAP_NUMBER           SDL_ttf.font.outline.line_cap"
#define TTF_PROP_FONT_OUTLINE_LINE_JOIN_NUMBER          SDL_ttf.font.outline.line_join"
#define TTF_PROP_FONT_OUTLINE_MITER_LIMIT_NUMBER        SDL_ttf.font.outline.miter_limit"</code></pre><h2>DESCRIPTION</h2>
<p>The following read-write properties are provided by SDL:</p>

<p>• <b>TTF_PROP_FONT_OUTLINE_LINE_CAP_NUMBER</b> : <br/> The FT_Stroker_LineCap value used when setting the font outline, defaults <br/> to <b>FT_STROKER_LINECAP_ROUND</b> .</p>
<p>• <b>TTF_PROP_FONT_OUTLINE_LINE_JOIN_NUMBER</b> : <br/> The FT_Stroker_LineJoin value used when setting the font outline, <br/> defaults to <b>FT_STROKER_LINEJOIN_ROUND</b> .</p>
<p>• <b>TTF_PROP_FONT_OUTLINE_MITER_LIMIT_NUMBER</b> : <br/> The FT_Fixed miter limit used when setting the font outline, defaults to <br/> 0.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>font</i></dt> 
<dd>the font to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
