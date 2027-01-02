---
title: "TTF_SubString(3)"
name: "ttf_substring"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_substring/"
description: "TTF_SubString – The representation of a substring within text."
---

<p>TTF_SubString – The representation of a substring within text.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
typedef struct TTF_SubString
{
    TTF_SubStringFlags flags;   /**&lt; The flags for this substring */
    int offset;                 /**&lt; The byte offset from the beginning of the text */
    int length;                 /**&lt; The byte length starting at the offset */
    int line_index;             /**&lt; The index of the line that contains this substring */
    int cluster_index;          /**&lt; The internal cluster index, used for quickly iterating */
    SDL_Rect rect;              /**&lt; The rectangle, relative to the top left of the text, containing the substring */
} TTF_SubString;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_GetNextTextSubString</b>(3), <b>•</b>(3), <b>TTF_GetPreviousTextSubString</b>(3), <b>•</b>(3), <b>TTF_GetTextSubString</b>(3), <b>•</b>(3), <b>TTF_GetTextSubStringForLine</b>(3), <b>•</b>(3), <b>TTF_GetTextSubStringForPoint</b>(3), <b>•</b>(3), <b>TTF_GetTextSubStringsForRange</b>(3)</p>
