---
title: "TTF_SubStringFlags(3)"
name: "ttf_substringflags"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_substringflags/"
description: "TTF_SubStringFlags – Flags for TTF_SubString"
---

<p>TTF_SubStringFlags – Flags for <b>TTF_SubString</b></p>
 <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
typedef Uint32 TTF_SubStringFlags;
#define TTF_SUBSTRING_DIRECTION_MASK    0x000000FF  /**&lt; The mask for the flow direction for this substring */
#define TTF_SUBSTRING_TEXT_START        0x00000100  /**&lt; This substring contains the beginning of the text */
#define TTF_SUBSTRING_LINE_START        0x00000200  /**&lt; This substring contains the beginning of line `line_index` */
#define TTF_SUBSTRING_LINE_END          0x00000400  /**&lt; This substring contains the end of line `line_index` */
#define TTF_SUBSTRING_TEXT_END          0x00000800  /**&lt; This substring contains the end of the text */</code></pre><h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SubString</b>(3type)</p>
