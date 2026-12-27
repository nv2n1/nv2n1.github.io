---
title: "SDL_GetRectIntersectionFloat(3)"
name: "sdl_getrectintersectionfloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrectintersectionfloat/"
description: "SDL_GetRectIntersectionFloat – Calculate the intersection of two rectangles with float precision."
---

<p>SDL_GetRectIntersectionFloat – Calculate the intersection of two rectangles with float precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_rect.h&gt;
bool SDL_GetRectIntersectionFloat(const SDL_FRect *A, const SDL_FRect *B, SDL_FRect *result);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>result</b> is NULL then this function will return false.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>A</i></dt> 
<dd>an <b>SDL_FRect</b> structure representing the first rectangle.</dd> 
<dt><i>B</i></dt> 
<dd>an <b>SDL_FRect</b> structure representing the second rectangle.</dd> 
<dt><i>result</i></dt> 
<dd>an <b>SDL_FRect</b> structure filled in with the intersection of rectangles <b>A</b> and <b>B</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if there is an intersection, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HasRectIntersectionFloat</b>(3)</p>
