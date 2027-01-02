---
title: "TTF_HintingFlags(3)"
name: "ttf_hintingflags"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_hintingflags/"
description: "TTF_HintingFlags – Hinting flags for TTF (TrueType Fonts)"
---

<p>TTF_HintingFlags – Hinting flags for TTF (TrueType Fonts)</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
typedef enum TTF_HintingFlags
{
    TTF_HINTING_INVALID = -1,
    TTF_HINTING_NORMAL,         /**&lt; Normal hinting applies standard grid-fitting. */
    TTF_HINTING_LIGHT,          /**&lt; Light hinting applies subtle adjustments to improve rendering. */
    TTF_HINTING_MONO,           /**&lt; Monochrome hinting adjusts the font for better rendering at lower resolutions. */
    TTF_HINTING_NONE,           /**&lt; No hinting, the font is rendered without any grid-fitting. */
    TTF_HINTING_LIGHT_SUBPIXEL  /**&lt; Light hinting with subpixel rendering for more precise font edges. */
} TTF_HintingFlags;</code></pre><h2>DESCRIPTION</h2>
<p>This enum specifies the level of hinting to be applied to the font rendering. The hinting level determines how much the font's outlines are adjusted for better alignment on the pixel grid.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_SetFontHinting</b>(3), <b>•</b>(3), <b>TTF_GetFontHinting</b>(3)</p>
