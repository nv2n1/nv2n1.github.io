---
title: "TTF_Direction(3)"
name: "ttf_direction"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_direction/"
description: "TTF_Direction – Direction flags"
---

<p>TTF_Direction – Direction flags</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
typedef enum TTF_Direction
{
  TTF_DIRECTION_INVALID = 0,
  TTF_DIRECTION_LTR = 4,        /**&lt; Left to Right */
  TTF_DIRECTION_RTL,            /**&lt; Right to Left */
  TTF_DIRECTION_TTB,            /**&lt; Top to Bottom */
  TTF_DIRECTION_BTT             /**&lt; Bottom to Top */
} TTF_Direction;</code></pre><h2>DESCRIPTION</h2>
<p>The values here are chosen to match</p>
<p> <br/> ⟨URL: ⟩</p>
<p>.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetFontDirection</b>(3)</p>
