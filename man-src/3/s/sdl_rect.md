---
title: "sdl_rect(3)"
name: "sdl_rect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rect/"
description: "SDL_Rect – A rectangle, with the origin at the upper left (using integers)."
---

<p>SDL_Rect – A rectangle, with the origin at the upper left (using integers).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_rect.h&gt;
typedef struct SDL_Rect
{
    int x, y;
    int w, h;
} SDL_Rect;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RectEmpty</b>(3), <b>SDL_RectsEqual</b>(3), <b>SDL_HasRectIntersection</b>(3), <b>SDL_GetRectIntersection</b>(3), <b>SDL_GetRectAndLineIntersection</b>(3), <b>SDL_GetRectUnion</b>(3), <b>SDL_GetRectEnclosingPoints</b>(3)</p>
