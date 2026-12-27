---
title: "SDL_FRect(3)"
name: "sdl_frect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_frect/"
description: "SDL_FRect – A rectangle stored using floating point values."
---

<p>SDL_FRect – A rectangle stored using floating point values.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_rect.h&gt;
typedef struct SDL_FRect
{
    float x;
    float y;
    float w;
    float h;
} SDL_FRect;</code></pre><h2>DESCRIPTION</h2>
<p>The origin of the coordinate space is in the top-left, with increasing values moving down and right. The properties <b>x</b> and <b>y</b> represent the coordinates of the top-left corner of the rectangle.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RectEmptyFloat</b>(3), <b>SDL_RectsEqualFloat</b>(3), <b>SDL_RectsEqualEpsilon</b>(3), <b>SDL_HasRectIntersectionFloat</b>(3), <b>SDL_GetRectIntersectionFloat</b>(3), <b>SDL_GetRectAndLineIntersectionFloat</b>(3), <b>SDL_GetRectUnionFloat</b>(3), <b>SDL_GetRectEnclosingPointsFloat</b>(3), <b>SDL_PointInRectFloat</b>(3)</p>
