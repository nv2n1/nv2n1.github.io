---
title: "TTF_FontStyleFlags(3)"
name: "ttf_fontstyleflags"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_fontstyleflags/"
description: "TTF_FontStyleFlags – Font style flags for TTF_Font"
---

<p>TTF_FontStyleFlags – Font style flags for <b>TTF_Font</b></p>
 <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
typedef Uint32 TTF_FontStyleFlags;
#define TTF_STYLE_NORMAL        0x00 /**&lt; No special style */
#define TTF_STYLE_BOLD          0x01 /**&lt; Bold style */
#define TTF_STYLE_ITALIC        0x02 /**&lt; Italic style */
#define TTF_STYLE_UNDERLINE     0x04 /**&lt; Underlined text */
#define TTF_STYLE_STRIKETHROUGH 0x08 /**&lt; Strikethrough text */</code></pre><h2>DESCRIPTION</h2>
<p>These are the flags which can be used to set the style of a font in SDL_ttf. A combination of these flags can be used with functions that set or query font style, such as <b>TTF_SetFontStyle</b> <br/> or</p>
<p><b>TTF_GetFontStyle</b> .</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetFontStyle</b>(3), <b>•</b>(3), <b>TTF_GetFontStyle</b>(3)</p>
