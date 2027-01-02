---
title: "TTF_Text(3)"
name: "ttf_text"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_text/"
description: "TTF_Text – Text created with TTF_CreateText ()"
---

<p>TTF_Text – Text created with <b>TTF_CreateText</b> ()</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
typedef struct TTF_Text
{
    char *text;             /**&lt; A copy of the UTF-8 string that this text object represents, useful for layout, debugging and retrieving substring text. This is updated when the text object is modified and will be freed automatically when the object is destroyed. */
    int num_lines;          /**&lt; The number of lines in the text, 0 if it's empty */
    int refcount;           /**&lt; Application reference count, used when freeing surface */
    TTF_TextData *internal; /**&lt; Private */
} TTF_Text;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_CreateText</b>(3), <b>•</b>(3), <b>TTF_GetTextProperties</b>(3), <b>•</b>(3), <b>TTF_DestroyText</b>(3)</p>
